import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("API key not found. Please check your .env file.")
client = OpenAI(api_key=api_key)
print("Chatbot is ready! Type your messages below (type 'exit' to quit).")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit","quit","bye"]:
        print("Chatbot: Goodbye!")
        break
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": user_input}]
        )
        print("Chatbot:", response.choices[0].message.content.strip())
    except Exception as e:
        print("Error:", e)