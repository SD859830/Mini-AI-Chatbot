def ask_question(query_engine, question):
    if not question.strip():
        return "⚠️ Please enter a valid question."

    try:
        response = query_engine.query(question)
        answer = str(response).strip()

        # 🔥 Safety filter for small models
        if (
            not answer or
            len(answer) < 5 or
            "not mentioned" in answer.lower()
        ):
            return "I don’t know based on the given data"

        return answer

    except Exception as e:
        return f"❌ Error: {str(e)}"