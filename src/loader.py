import os
from llama_index.core import SimpleDirectoryReader

def load_documents(data_path="data"):
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"❌ Folder '{data_path}' not found")

    if len(os.listdir(data_path)) == 0:
        raise ValueError("❌ Data folder is empty")

    print(f"📂 Loading documents from {data_path}...")

    documents = SimpleDirectoryReader(data_path).load_data()
    return documents