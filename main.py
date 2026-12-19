import streamlit as stream # Also, Tikenter works
from groq import Groq # Also, OpenAI works
from pypdf import PdfReader
from dotenv import load_dotenv

def main():
    load_dotenv() # Don't forget to use your API key
    stream.title('PDF Agent - Bilel K.')
    file = stream.file_uploader('Upload your PDF', type = 'pdf')
    if file:
        stream.success('Successfully uploaded!')
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text = text + page.extract_text() + '\n'
            data = stream.text_input('Your question!')
            if data:        
                client = Groq()
                responses = client.chat.completions.create(
                    model = "openai/gpt-oss-120b", # Other models also work
                    messages = [
                        {'role': 'system', 'content': '''
                        Put your prompt here.
                        ''' },
                        {'role': 'user', 'content': f"The user's question: {question} and the PDF content: {text}"}

                    ],
                )
                stream.text_area(responses.choices[0].message.content)






if __name__ == "__main__":
    main()
