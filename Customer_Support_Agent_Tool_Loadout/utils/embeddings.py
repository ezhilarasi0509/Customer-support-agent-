from langchain_ollama import OllamaEmbeddings
from config import EMBEDDING_MODEL, OLLAMA_BASE_URL


def build_embeddings():
    print(f"  Using OllamaEmbeddings (model={EMBEDDING_MODEL}, base_url={OLLAMA_BASE_URL})")
    return OllamaEmbeddings(model=EMBEDDING_MODEL, base_url=OLLAMA_BASE_URL)
