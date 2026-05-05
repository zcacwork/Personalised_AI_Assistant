import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def get_response(user_input, preferences=""):
    prompt = f"""
    You are a personal AI assistant for a student.

    User preferences:
    {preferences}

    User query:
    {user_input}

    Give a clear, simple, helpful answer.
    """

    response = model.generate_content(prompt)

    try:
        return response.text
    except:
        return "Sorry, I couldn't process that properly."