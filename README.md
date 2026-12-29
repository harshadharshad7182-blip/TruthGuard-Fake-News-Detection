# TruthGuard – Fake News Detection & Media Literacy Platform

TruthGuard is an AI-powered web application designed to help users identify suspicious news, understand misinformation, and develop responsible digital media habits.

## Features

- **AI News Detection:** Analyse news headlines and content using AI.
- **Media Literacy:** Learn about misinformation and responsible media usage.
- **Fact Checking:** Explore techniques and trusted resources for verifying information.
- **Knowledge Quiz:** Test your understanding of fake news and media literacy.
- **Report Fake News:** Submit suspicious news reports.
- **User Registration and Login:** Create an account and log in.

## Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- FastAPI
- SQLAlchemy
- SQLite

**AI Integration**
- Groq API

## Project Structure

```text
TruthGuard/
├── backend/
│   └── app/
│       ├── database/
│       ├── models/
│       ├── routes/
│       ├── schemas/
│       ├── services/
│       └── main.py
├── frontend/
│   ├── css/
│   ├── js/
│   ├── index.html
│   ├── news-detector.html
│   ├── media-literacy.html
│   ├── fact-checking.html
│   ├── quiz.html
│   ├── report.html
│   ├── login.html
│   └── register.html
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/harshadharshad7182-blip/TruthGuard-Fake-News-Detection.git
```

2. Navigate to the project directory:

```bash
cd TruthGuard-Fake-News-Detection
```

3. Create and activate a virtual environment.

4. Install the required Python packages.

5. Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

6. Start the backend from the `backend` directory:

```bash
uvicorn app.main:app --reload
```

7. Open the frontend using the VS Code Live Server extension.

## API Documentation

Once the backend is running, visit:

`http://127.0.0.1:8000/docs`

## Important Disclaimer

AI-generated news analysis is indicative only. Users should verify information through trusted sources before sharing it.

## Project Purpose

TruthGuard aims to promote digital awareness, critical thinking, and responsible information sharing.
