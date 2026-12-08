
# AI Interview Preparation Coach

A beginner-friendly interview practice application built with Python, Streamlit, and Google Gemini API.

The application generates five interview questions for a selected career field and difficulty level. Users can answer a question and receive constructive feedback from Gemini.

## Features

- Choose a career field.
- Select Beginner or Intermediate difficulty.
- Generate five interview questions.
- Write answers to interview questions.
- Receive AI feedback and improvement suggestions.
- Get an example of a stronger answer.
- Simple interface without login or database.

## Project Files

Keep these three files in the same folder:

ai-interview-preparation-coach/
    app.py
    README.md
    requirements.txt

## Requirements

- Python 3.10 or newer.
- Internet connection.
- Google Gemini API key.
- GitHub account.
- Streamlit Community Cloud account.

## 1. Get a Gemini API Key

1. Visit https://aistudio.google.com/
2. Sign in with your Google account.
3. Open the API key section.
4. Create an API key.
5. Copy your API key and keep it private.

Never publish your API key in GitHub or your Python code.

## 2. Create the Project on Your Laptop

1. Create a folder named ai-interview-preparation-coach.
2. Open the folder in Visual Studio Code.
3. Create app.py.
4. Create README.md.
5. Create requirements.txt.
6. Paste the corresponding code into each file.

## 3. Install and Run Locally

Open the VS Code terminal.

Create a virtual environment:

Windows:

python -m venv venv
venv\Scripts\activate

Install the libraries:

python -m pip install -r requirements.txt

Run the application:

python -m streamlit run app.py

Open the local address displayed in your terminal.
Usually:

http://localhost:8501

Paste your Gemini API key into the password field
in the left sidebar.

The application does not save the key locally.

## 4. Upload to GitHub Using the Website

1. Visit https://github.com/
2. Sign in to your account.
3. Click the + button.
4. Select New repository.
5. Enter the name:

ai-interview-preparation-coach

6. Select Public if you want a public repository.
7. Click Create repository.
8. Click Add file.
9. Select Upload files.
10. Upload app.py, README.md, and requirements.txt.
11. Enter a commit message:

Add AI Interview Preparation Coach

12. Click Commit changes.

Important: Never upload your Gemini API key.

## 5. Deploy on Streamlit Community Cloud

1. Visit https://share.streamlit.io/
2. Sign in using GitHub.
3. Click Create app.
4. Choose the option to deploy an existing app.
5. Select your GitHub repository.
6. Select branch: main.
7. Main file path: app.py.
8. Open Advanced settings.
9. Find the Secrets field.
10. Add the following setting:

GEMINI_API_KEY = "your-real-gemini-api-key"

11. Select Python 3.11 or 3.12 if asked.
12. Click Save.
13. Click Deploy.

Streamlit will install the libraries from requirements.txt
and launch the application.

When deployment finishes, you will receive a public
Streamlit application URL.

Keep your Gemini API key in Streamlit Secrets,
not in GitHub.

## 6. Update Your Application

1. Open your GitHub repository.
2. Select the file you want to update.
3. Click the pencil icon to edit it.
4. Make your changes.
5. Click Commit changes.

Streamlit Community Cloud normally detects repository
updates and redeploys the application automatically.

## Troubleshooting

ModuleNotFoundError:
Install the dependencies again:

python -m pip install -r requirements.txt

API key error:
Check your Gemini API key.

API quota error:
Check your Google AI Studio API limits.

Deployment error:
Check that app.py and requirements.txt are
in the root of your GitHub repository.

## How the Application Works

1. User selects a career field.
2. User selects difficulty.
3. Python sends a prompt to Gemini.
4. Gemini generates five questions.
5. User writes an answer.
6. Gemini evaluates the answer.
7. Streamlit displays the feedback.

## Important Note

This is an educational project. AI-generated
questions and feedback can sometimes be inaccurate.
Use trusted learning materials to verify technical information.
