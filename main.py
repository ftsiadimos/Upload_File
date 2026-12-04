from pathlib import Path

from dotenv import load_dotenv

# Load .flaskenv first, then .env (both override previous values).
# This must happen BEFORE importing the app package, because app.config
# reads environment variables (e.g. FLASK_SECRET_KEY) at import time.
base_dir = Path(__file__).resolve().parent
load_dotenv(base_dir / ".flaskenv", override=True)
load_dotenv(base_dir / ".env", override=True)

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
