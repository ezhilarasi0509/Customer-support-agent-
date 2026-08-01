import os

from dotenv import load_dotenv

# Load .env here so these constants reflect it regardless of import order.
# (The notebook imports `config` before its own load_dotenv() cell runs, so
# without this the values below would always fall back to their defaults.)
load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # kept for optional fallback; unused with Ollama
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3:4b")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0"))
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "nomic-embed-text")


# Chroma persistence
PERSIST_DIR = os.getenv("PERSIST_DIR", ".chroma_tools_ollama")


RETURN_POLICY_DAYS = int(os.getenv("RETURN_POLICY_DAYS", "30"))