import os
from dotenv import load_dotenv
import google.generativeai as genai
from ticket_tool import create_ticket

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

chat_history = []

with open("data/faq.txt", "r") as file:
    company_info = file.read()

def ask_agent(question):

    chat_history.append(f"Customer: {question}")

    if "create ticket" in question.lower():
        return create_ticket(question)

    prompt = f"""
    You are a customer support assistant.

    Conversation History:
    {chr(10).join(chat_history)}
.

    Company Information:
    {company_info}

    Customer Question:
    {question}
    """

    response = model.generate_content(prompt)

    return response.text