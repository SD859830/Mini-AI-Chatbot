from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.core import Settings

def setup_ollama():
    # 🔥 Lightweight LLM (works on low RAM)
    Settings.llm = Ollama(
        model="tinyllama",
        request_timeout=120.0,
        temperature=0.1
    )

    # 🔥 Best lightweight embedding model
    Settings.embed_model = OllamaEmbedding(
        model_name="nomic-embed-text"
    )