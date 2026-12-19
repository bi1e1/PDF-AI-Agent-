# PDF AI Agent

So today I finished my first project as a Junior AI Engineer! It's an agent that answers people's questions about a PDF they upload. I used the Groq API for this project.

## Screenshot:
![PDF Agent Screenshot](/assets/PDFAgent-BilelK.png)

## How it works ?
1. The user uploads a PDF file.
2. The system reads and extracts the content.
3. The AI receives the user's prompt along with the extracted PDF content.
4. It structures the response according to the system prompt instructions.
5. Finally, it returns the formatted response to the user.

## Coding Ideas:

- Use Streamlit to build the web interface.
- Use the "pypdf" library to extract content from PDF files.
- Use Groq or OpenAI as the AI client.
- Use the "python-dotenv" library to automatically load environment variables from the ".env" file.
- Create a system prompt to guide the AI agent and generate better responses.

## Project Structure

```text
PDF-AI-Agent-/
│
├── main.py
├── requirements.txt
├── .env
└── README.md
```



# Setup Windows :

## Don't forget to add your Api key And the system prompt

```bash

git clone https://github.com/bi1e1/PDF-AI-Agent-.git
cd PDF-AI-Agent-
python -m venv venv 
source venv/Scripts/activate.bat
pip install -r requirements.txt
streamlit run main.py
```

# Setup for linux users: 

## Don't forget to add your Api Key and the system prompt

```bash
sudo apt install git
git clone https://github.com/bi1e1/PDF-AI-Agent-.git
cd PDF-AI-Agent-
python3 -m venv venv 
source venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```



## Architecture Diagram:

```mermaid
flowchart TD
    A[The app opens] --> B{PDF uploaded?}

    B -->|Yes| C[Upload success message]
    C --> D[The system extracts the PDF content]
    D --> E[The text input field appears]
    E --> F[The user writes a question]
    F --> G[The AI agent receives the system prompt, user's question, and PDF content]
    G --> H[The agent generates the response and displays it]

    H -->|Ask another question| F
    B -->|No| I[Nothing happens]
```


## Features :
- Save chats and uploaded content
- Give the agent memory
- Keep improving the design
