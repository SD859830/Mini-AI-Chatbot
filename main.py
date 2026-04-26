from src.loader import load_documents
from src.indexer import create_index
from src.query_engine import create_query_engine
from src.chatbot import ask_question
from src.settings import setup_ollama

def main():
    try:
        # Step 0: Setup local LLM
        setup_ollama()

        # Step 1: Load documents
        documents = load_documents("data")

        # Step 2: Create index
        index = create_index(documents)

        # Step 3: Create query engine
        query_engine = create_query_engine(index)

        print("\n🤖 Mini AI FAQ Chatbot (LOW-END OPTIMIZED)")
        print("Type 'exit' to quit\n")

        while True:
            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("👋 Goodbye!")
                break

            response = ask_question(query_engine, user_input)
            print(f"Bot: {response}\n")

    except Exception as e:
        print(f"❌ Startup Error: {str(e)}")

if __name__ == "__main__":
    main()