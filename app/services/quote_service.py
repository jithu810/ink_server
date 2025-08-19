import random
from .db import session, Quote
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key)

fallback_quotes = [
    {"quote": "Believe in yourself!", "author": "Unknown"},
    {"quote": "Success is the sum of small efforts.", "author": "Robert Collier"},
    {"quote": "Don’t wait. The time will never be just right.", "author": "Napoleon Hill"}
]

def generate_and_store_quote():
    """Generates a new quote via OpenAI (or fallback) and stores it in DB"""
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{
                "role": "user", 
                "content": (
                    "Generate a short, unique, and fresh motivational quote in 2 sentences. "
                    "The quote should be varied each time, covering topics like inspiration, "
                    "motivation, personal growth, life lessons, creativity, or knowledge. "
                    "Avoid repeating common phrases or quotes. Make it engaging and thought-provoking."
                )
            }],
            temperature=0.8,
            max_tokens=100
        )
        quote_text = response.choices[0].message.content.strip()
        source = "AI"
    except Exception as e:
        fallback = random.choice(fallback_quotes)
        quote_text = fallback["quote"]
        source = "fallback"
        print("OpenAI API error, using fallback quote:", e)
        print("Fallback Quote Used:", fallback)

    # Save to DB
    new_quote = Quote(
        quote=quote_text,
        author="AI" if source=="AI" else fallback.get("author", "Unknown"),
        source=source
    )
    session.add(new_quote)
    session.commit()
    print("Quote inserted into DB:")
    return new_quote
