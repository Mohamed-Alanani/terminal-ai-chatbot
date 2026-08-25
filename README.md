````markdown
# Terminal AI Chatbot

A simple Python terminal chatbot built to practice practical AI Engineering and LLM application development.

The chatbot connects to an OpenAI model through the OpenAI Python SDK, maintains conversation history, and streams responses as they are generated.

## Features

- Chat with an OpenAI LLM from the terminal
- Conversation history
- System prompt
- Streaming responses
- Environment variable configuration
- Basic API error handling
- Modular project structure

## Project Structure

```text
terminal-chatbot/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── llm.py
│   └── conversation.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
````

### Main Files

**`main.py`**
Runs the chatbot, handles user input, and displays the AI responses.

**`llm.py`**
Handles communication with the OpenAI API and streams the model's response.

**`conversation.py`**
Stores the system, user, and assistant messages so the model can use the conversation history.

**`config.py`**
Loads the API key and other application settings.

**`.env`**
Stores the OpenAI API key locally. This file should never be uploaded to GitHub.

## Architecture

```text
User
 │
 ▼
main.py
 │
 ▼
conversation.py
 │
 ▼
llm.py
 │
 ▼
OpenAI SDK
 │
 ▼
OpenAI API
 │
 ▼
LLM
 │
 ▼
AI Response
```

## Technologies

* Python
* OpenAI Python SDK
* OpenAI API
* python-dotenv
* Git
* GitHub

## Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd terminal-chatbot
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate it

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add your API key

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-5-mini
```

Do not commit the `.env` file to GitHub.

### 6. Run the chatbot

```bash
python3 -m app.main
```

## Example

```text
Terminal AI Chatbot
Type 'exit' to quit.

You: My name is Mohammed.

AI: Nice to meet you, Mohammed!

You: What is my name?

AI: Your name is Mohammed.

You: What is an API?

AI: An API is a way for software applications to communicate with each other.

You: exit

Goodbye!
```

## What I Learned

This project helped me understand the basic workflow of an LLM application:

```text
User
 ↓
Python Application
 ↓
Conversation History
 ↓
LLM Service
 ↓
OpenAI API
 ↓
LLM
 ↓
Response
 ↓
User
```

The main concepts practiced were:

* LLM APIs
* OpenAI SDK
* System, user, and assistant messages
* Conversation context
* Prompt engineering
* Streaming responses
* Environment variables
* API error handling
* Python project structure
* Git and GitHub

## Future Improvements

Possible extensions include:

* RAG and vector search
* Tool/function calling
* Persistent conversation storage
* FastAPI backend
* Web interface
* MCP integrations

```
```
