# PDF AI Agent

So today I finished my first project as a Junior AI Engineer! It's an agent that answers people's questions about a PDF they upload. I used the Groq API for this project.

## How it works ?
1. The user uploads a PDF file.
2. The system reads and extracts the content.
3. The AI receives the user's prompt along with the extracted PDF content.
4. It structures the response according to the system prompt instructions.
5. Finally, it returns the formatted response to the user.

## Architecture Diagram:
'''mermaid
flowchart TD
    A[The app opens] --> B{PDF uploaded?}
    B --> |Yes| C[Upload success message] --> D[The system extracts the PDF content] --> E[The text input field appears] --> F[The user writes a question] --> G[The AI agent receives the system prompt, the user's question, and the PDF content] --> H[The agent generates the response and the system displays it]
    H --> |Ask another question| F
    B --> |No| I[Nothing happens]
'''



## Features that i ant to add it 
• Save chats and uploaded content
• Give the agent memory
• Keep improving the design
