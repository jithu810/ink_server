import os
from dotenv import load_dotenv
from openai import OpenAI
import random

load_dotenv()  # Load .env

# Load API key
openai_api_key = os.getenv("OPENAI_API_KEY")

# Initialize client
client = OpenAI(api_key=openai_api_key)

fallback_quotes = [
    {"quote": "Believe in yourself!", "author": "Unknown"},
    {"quote": "Success is the sum of small efforts.", "author": "Robert Collier"},
    {"quote": "Don’t wait. The time will never be just right.", "author": "Napoleon Hill"}
]

def generate_ai_quote():
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": "Give me a short motivational quote in two sentence"}],
            temperature=0.8,
            max_tokens=100
        )
        quote_text = response.choices[0].message.content.strip()
        print("AI Quote Generated:", quote_text)
        return {
            "quote": quote_text,
            "author": "AI",
            "source": "AI"
        }
    except Exception as e:
        fallback = random.choice(fallback_quotes)
        print("OpenAI API error:", e)
        print("Fallback Quote Used:", fallback)
        return {
            "quote": fallback["quote"],
            "author": fallback["author"],
            "source": "fallback"
        }
