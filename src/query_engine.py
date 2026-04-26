from llama_index.core import PromptTemplate

def create_query_engine(index):
    qa_prompt = PromptTemplate(
        "You are a strict FAQ assistant.\n"
        "Answer ONLY from the provided context.\n"
        "If the answer is not found, say exactly:\n"
        "'I don’t know based on the given data'\n\n"
        "Context:\n{context_str}\n\n"
        "Question: {query_str}\nAnswer:"
    )

    query_engine = index.as_query_engine(
        similarity_top_k=2,   # keep this
        text_qa_template=qa_prompt
    )

    return query_engine