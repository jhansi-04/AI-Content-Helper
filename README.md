**AI Content Helper**



AI Content Helper is a Django-based web application that helps users generate content using AI and compare paragraphs and documents to identify similarities.



Features:



\- \*\*AI Content Generation:\*\* Generate text content using an AI-powered text helper.

\- \*\*Paragraph Comparison:\*\* Compare two text paragraphs and identify their similarity.

\- \*\*Document Comparison:\*\* Upload and compare documents to analyze content similarities.

\- \*\*PDF Support:\*\* Upload PDF documents for text extraction and comparison.

\- \*\*Word Document Support:\*\* Upload `.docx` files for text extraction and comparison.

\- \*\*Web-Based Interface:\*\* Simple interface for accessing the application's features.



Technologies Used:

\- Python

\- Django

\- HTML, CSS, JavaScript

\- Cohere API

\- PyPDF2

\- python-docx

\- NLTK

\- Google Custom Search API



&#x20;Project Structure:



AI Content Helper/

│

├── AI\_Content\_Helper/

│   ├── settings.py

│   ├── urls.py

│   ├── asgi.py

│   └── wsgi.py

│

├── alcontentai/

│   ├── algorithm/

│   ├── migrations/

│   ├── static/

│   ├── templates/

│   ├── admin.py

│   ├── apps.py

│   ├── models.py

│   ├── url.py

│   └── views.py

│

├── .env.example

├── .gitignore

├── manage.py

├── requirements.txt

└── README.md



Installation and Setup



1\. Clone the repository:

git clone <YOUR\_GITHUB\_REPOSITORY\_URL>

cd AI-project-original



2\. Create a virtual environment:

python -m venv venv



3\. Activate the virtual environment:

Windows:

venv\\Scripts\\activate



4\. Install dependencies:

python -m pip install -r requirements.txt



5\. Configure environment variables:

Create a `.env` file in the project root using `.env.example` as a reference.



Add your own API credentials and Django secret key:

env

COHERE\_API\_KEY=your\_cohere\_api\_key

GOOGLE\_API\_KEY=your\_google\_api\_key

DJANGO\_SECRET\_KEY=your\_django\_secret\_key



Never upload your actual `.env` file or API credentials to GitHub.



6\. Apply database migrations:

python manage.py migrate



7\. Start the development server:

python manage.py runserver



Open the application in your browser:

text

http://127.0.0.1:8000



Usage:

1\. Open the application in your browser.

2\. Use the AI Content Helper to generate text.

3\. Enter two paragraphs to compare their similarity.

4\. Upload PDF or Word documents to compare their content.

5\. Review the generated results.



Environment Requirements:

\- Python

\- pip

\- Django

\- Internet connection for API-based features

\- Required API credentials for AI and web-search functionality



Note:

This project was developed as a Python and Django application to explore AI-based content generation, text similarity, and document comparison.
