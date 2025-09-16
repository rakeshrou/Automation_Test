import os
from dotenv import load_dotenv

load_dotenv()  # loads .env if present at project root

def env(key: str, default: str | None = None) -> str | None:
    return os.getenv(key, default)
