from app import create_app
from app.services.quote_service import generate_and_store_quote
import threading
import time
from datetime import datetime

app = create_app()

def background_quote_generator():
    while True:
        quote = generate_and_store_quote()
        # Print timestamp when quote generated
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Quote generated: {quote.quote}")
        time.sleep(50)  # every 50 seconds (adjust as needed)

if __name__ == "__main__":
    threading.Thread(target=background_quote_generator, daemon=True).start()
    app.run(host="0.0.0.0", port=5000)
