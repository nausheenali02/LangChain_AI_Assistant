# LangChain AI Assistant

## Overview

LangChain AI Assistant is an interactive conversational AI application built using Python, LangChain, Streamlit, and Google's Gemini API.

The application demonstrates how LangChain can connect language models with prompt templates and conversation history to create a conversational assistant.

## Features

- **Gemini Integration:** Connects Google's Gemini model through LangChain.
- **Prompt Templates:** Structures system instructions and user prompts.
- **LLM Chains:** Uses LangChain Expression Language (LCEL) to connect prompts and the language model.
- **Conversation Memory:** Maintains conversation history during a session.
- **Interactive Chat Interface:** Provides a simple Streamlit-based interface.
- **Clear Conversation:** Allows users to reset the conversation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| LangChain | LLM orchestration |
| LangChain Google GenAI | Gemini integration |
| Google Gemini | AI response generation |
| Streamlit | Interactive interface |
| python-dotenv | Environment configuration |

## Project Structure

```text
LangChain_AI_Assistant/
│
├── chains/
│   ├── __init__.py
│   └── assistant.py
│
├── app.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nausheenali02/LangChain_AI_Assistant
cd LangChain_AI_Assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your API key from Google AI Studio.

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the application at:

`http://localhost:8501`

## Demonstration

Example conversation:

**User:** My name is Alex and I am learning Artificial Intelligence.

**Assistant:** It's great to meet you, Alex!

**User:** What is my name and what am I learning?

**Assistant:** Your name is Alex, and you are learning Artificial Intelligence!

This demonstrates the conversation history functionality.

## Learning Outcomes

- Understanding LangChain architecture.
- Integrating Gemini with LangChain.
- Working with prompt templates.
- Building chains using LCEL.
- Maintaining conversation history.
- Developing conversational AI applications.

## Author

**Nausheen Ali**

GitHub: https://github.com/nausheenali02

Project: LangChain AI Assistant
