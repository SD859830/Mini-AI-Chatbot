from llama_index.core import VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter

def create_index(documents):
    if not documents:
        raise ValueError("❌ No documents provided")

    print("⚙️ Creating index (optimized chunking)...")

    splitter = SentenceSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    nodes = splitter.get_nodes_from_documents(documents)

    index = VectorStoreIndex(nodes)

    return index