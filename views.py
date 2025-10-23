from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import get_template
from django.template import TemplateDoesNotExist
from difflib import SequenceMatcher
from docx import Document
import PyPDF2
import os
import cohere
from dotenv import load_dotenv

from .algorithm import main, fileSimilarity

# Load environment variables
co = cohere.Client("YJDyRQPv7ZamJQy9Jxq29Qt5eJccWXKugY1U6GZu")  # use secure storage for production

# ---------------------- Static Views ----------------------

def home(request):
    return render(request, 'pc/homePage.html')

def documentUpload(request):
    return render(request, 'pc/documentUpload.html')

def textUpload(request):
    return render(request, 'pc/textUpload.html')

def comparetextCheck(request):
    return render(request, 'pc/comparetextCheck.html')

def comparefilecheck(request):
    return render(request, 'pc/comparefilecheck.html')

def helpus(request):
    return render(request, 'pc/help.html')

def contactus(request):
    return render(request, 'pc/contactus.html')

def document_ai_helper(request):
    return HttpResponse("Document AI Helper is working.")

# ---------------------- AI Chat View ----------------------

def test(request):
    if request.method == 'POST':
        user_input = request.POST.get('q')
        try:
            response = co.chat(
                chat_history=[],
                message=user_input,
                model='command-r'
            )
            return render(request, 'pc/test.html', {'chat_response': response.text})
        except Exception as e:
            return render(request, 'pc/test.html', {'error': str(e)})
    return render(request, 'pc/test.html')

# ---------------------- Document Similarity (One File vs Internet) ----------------------

def filetest(request):
    if request.method == 'POST':
        uploaded_file = request.FILES.get('docfile')
        if not uploaded_file:
            return render(request, 'pc/documentUpload.html', {'error': 'No file uploaded.'})

        try:
            file_text = extract_text_from_file(uploaded_file)
            percent_list, link_list = main.findSimilarity(file_text)

            if not isinstance(percent_list, (list, tuple)) or not isinstance(link_list, (list, tuple)):
                raise TypeError("Expected lists or tuples for similarity results.")

            filtered_results = [
                (round(float(p) * 100, 2), l)
                for p, l in zip(percent_list, link_list)
                if isinstance(p, (float, int)) and 0 <= float(p) <= 1 and float(p) > 0.75
            ]

            if not filtered_results:
                return render(request, 'pc/documentUpload.html', {'message': 'No relevant content found.'})

            filtered_results.sort(key=lambda x: x[0], reverse=True)

            return render(request, 'pc/documentUpload.html', {'results': filtered_results})

        except Exception as e:
            return render(request, 'pc/documentUpload.html', {'error': f'Similarity check failed: {str(e)}'})

    return render(request, 'pc/documentUpload.html')

# ---------------------- Text vs Text Similarity ----------------------

def twofiletest1(request):
    if request.method == 'POST':
        text1 = request.POST.get('text1')
        text2 = request.POST.get('text2')

        if not text1 or not text2:
            return render(request, 'pc/comparetextCheck.html', {'error': 'Both text fields are required.'})

        ratio = SequenceMatcher(None, text1, text2).ratio()
        similarity_percentage = round(ratio * 100, 2)

        return render(request, 'pc/comparetextCheck.html', {'result': similarity_percentage})

    return render(request, 'pc/comparetextCheck.html')

# ---------------------- File vs File Similarity ----------------------

def twofilecompare1(request):
    if request.method == 'POST':
        doc1 = request.FILES.get('docfile1')
        doc2 = request.FILES.get('docfile2')

        if not doc1 or not doc2:
            return render(request, 'pc/comparefilecheck.html', {'error': 'Please upload both files.'})

        try:
            text1 = extract_text_from_file(doc1)
            text2 = extract_text_from_file(doc2)
            similarity_score = round(fileSimilarity.findFileSimilarity(text1, text2), 2)

            return render(request, 'pc/comparefilecheck.html', {'result': similarity_score})
        except Exception as e:
            return render(request, 'pc/comparefilecheck.html', {'error': f'Error comparing files: {str(e)}'})

    return render(request, 'pc/comparefilecheck.html')

# ---------------------- Utility Functions ----------------------

def extract_text_from_file(file_obj):
    filename = file_obj.name.lower()
    try:
        if filename.endswith('.txt'):
            return file_obj.read().decode('utf-8', errors='ignore')
        elif filename.endswith('.docx'):
            document = Document(file_obj)
            return '\n'.join(para.text for para in document.paragraphs)
        elif filename.endswith('.pdf'):
            reader = PyPDF2.PdfReader(file_obj)
            return ''.join(page.extract_text() or '' for page in reader.pages)
        else:
            raise ValueError("Unsupported file type. Only .txt, .docx, and .pdf are allowed.")
    except Exception as e:
        raise ValueError(f"Failed to extract text from file: {str(e)}")

# Optional test utility
def test_template_lookup():
    try:
        get_template('pc/comparetextCheck.html')
    except TemplateDoesNotExist:
        print("TEMPLATE NOT FOUND: pc/comparetextCheck.html")
        from django.conf import settings
        print("Template DIRS:", settings.TEMPLATES[0]['DIRS'])
        for dirpath, dirnames, filenames in os.walk(settings.BASE_DIR):
            for filename in filenames:
                if filename == "comparetextCheck.html":
                    print("Found at:", os.path.join(dirpath, filename))