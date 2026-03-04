import ollama
from tools import website_search


def agent_response(question, store):
    trigger_words = ["search", "find", "look up", "website"]

    if any(word in question.lower() for word in trigger_words):
        print("🔧 Tool Triggered: Website Search")

        context = website_search(store, question)

        prompt = f"""
Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    else:
        print("💬 Direct LLM Answer")

        prompt = question

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]