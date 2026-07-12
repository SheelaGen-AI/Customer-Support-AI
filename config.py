import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ==========================
# OpenAI
# ==========================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

# ==========================
# FAISS
# ==========================

FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH")

# ==========================
# Google Sheets
# ==========================

GOOGLE_SHEET_NAME = os.getenv("GOOGLE_SHEET_NAME")
GOOGLE_CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE")

# ==========================
# Logging
# ==========================

LOG_FILE = os.getenv("LOG_FILE")

# ==========================
# Confidence Threshold
# ==========================

CONFIDENCE_THRESHOLD = float(
    os.getenv("CONFIDENCE_THRESHOLD", "0.75")
)

# ==========================
# Basic Validation
# ==========================

required_variables = {
    "OPENAI_API_KEY": OPENAI_API_KEY,
    "OPENAI_MODEL": OPENAI_MODEL,
    "EMBEDDING_MODEL": EMBEDDING_MODEL,
    "FAISS_INDEX_PATH": FAISS_INDEX_PATH,
    "LOG_FILE": LOG_FILE,
}

missing = [key for key, value in required_variables.items() if not value]

if missing:
    raise ValueError(
        f"Missing environment variables: {', '.join(missing)}"
    )