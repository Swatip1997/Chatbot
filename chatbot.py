import os
from dotenv import load_dotenv
import google.generativeai as genai


load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash", system_instruction="A helpful coding assistant")
chat=model.start_chat()
print("Chatbot is ready! Type 'quit' to exit.")
print("-" * 40)
while True:
    message=input("You: ")
    if message=="quit":
        break
    reply=chat.send_message(message)
    response=reply.text
    print("Bot: ",response)
