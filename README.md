# PDF AI Agent

Today, I finished my first project on my journey to becoming a Junior AI Engineer!

PDF AI Agent is an application that allows users to upload a PDF file and ask questions about its content. The agent uses the Groq API to generate answers based on the uploaded document.

## Screenshot:

![PDF Agent Screenshot](assets/PDFAgent-BilelK.png)

## How It Works:

1. The user uploads a PDF file.
2. The system extracts the text from the PDF.
3. The AI agent receives the user's question, the extracted PDF content, and the system prompt.
4. The agent generates a response based on the system prompt instructions.
5. The application displays the response to the user.

## Coding Ideas:

- Use Streamlit to build the web interface.
- Use the "pypdf" library to extract text from PDF files.
- Use Groq as the AI client.
- Use the "python-dotenv" library to automatically load environment variables from the ".env" file.
- Create a system prompt to guide the AI agent and generate relevant responses.

## Project Structure:

```text
PDF-AI-Agent-/
│
├── main.py
├── requirements.txt
├── .env
└── README.md
```
# Setup and Installation:

## Windows:

1. Clone the repository :
   
```bash
git clone https://github.com/bi1e1/PDF-AI-Agent-.git
cd PDF-AI-Agent-
```
2. Create a virtual environment:
   
```bash
python -m venv venv
```
3. Activate the virtual environment:
   
```bash
venv\Scripts\activate
```
4. Install the dependencies:
   
```bash
pip install -r requirements.txt
```
5. Run the application:
   
```bash
streamlit run main.py
```

# Linux:

1. Install Git and clone the repository:
```bash
sudo apt install git
git clone https://github.com/bi1e1/PDF-AI-Agent-.git
cd PDF-AI-Agent-
```
2. Create a virtual environment:

```bash
python3 -m venv venv
```
3. Activate the virtual environment:

```bash
source venv/bin/activate
```

4. Install the dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
streamlit run main.py
```

## Configuration:

Before running the application:

- Add your Groq API key to the ".env" file.
- Make sure the system prompt is configured in the code.

## Important: Never upload your real API key or ".env" file to GitHub.

## Architecture Diagram:
```mermaid
flowchart TD
    A([Open App]) --> B{PDF uploaded?}

    B -->|No| C[Wait for PDF upload]
    C --> B

    B -->|Yes| D[Extract PDF Text]
    D --> E[Display Question Input]
    E --> F[User Asks a Question]
    F --> G[AI Agent]
    G --> H[Generate Response]
    H --> I[Display Answer]
    I --> J{Another Question?}

    J -->|Yes| E
    J -->|No| K([End])
```
## Future Improvements:

- Save chat history and uploaded content.
- Give the agent memory.
- Continue improving the user interface and design.
