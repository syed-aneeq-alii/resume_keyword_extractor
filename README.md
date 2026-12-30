For setting up project 1st time:

Step 1. Open the extracted project folder in VS Code.
Step 2. Open the VS Code terminal (`Ctrl + ``).
Step 3. Create a new virtual environment: python -m venv venv
Step 4. Activate it: .\venv\Scripts\Activate.ps1
Step 5. Install the required libraries: pip install -r requirements.txt
Step 6. Install the spaCy English language model: python -m spacy download en_core_web_sm
Step 7. Download the NLTK language data required: python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
Step 8. Run the application: python -m streamlit run app.py

Streamlit will provide a local address, usually: http://localhost:8501

--------------------------------------------------------------------------------------------------------------------------------------------------

To open the project (if locally setup): 

1. Open the project's folder
2. Go to terminal and type: .\venv\Scripts\Activate.ps1(venv will be shown before path)
3. Launch: python -m streamlit run resume_matcher_app.py
4. Chrome will be opened
