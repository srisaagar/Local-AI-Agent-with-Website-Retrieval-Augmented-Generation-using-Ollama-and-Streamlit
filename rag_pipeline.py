from scraper import scrape_website
from chunker import chunk_text
from embedder import get_embedding
from vector_store import VectorStore
import ollama


def build_index(url):
    print("Scraping website...")
    content = scrape_website(url)

    print("Chunking text...")
    chunks = chunk_text(content)

    print(f"Total chunks: {len(chunks)}")

    print("Creating embeddings and building index...")
    first_embedding = get_embedding(chunks[0])
    dimension = len(first_embedding)

    store = VectorStore(dimension)

    for chunk in chunks:
        embedding = get_embedding(chunk)
        store.add(embedding, chunk)

    return store


def generate_answer(context_chunks, question):
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful AI assistant.
Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


if __name__ == "__main__":
    url = input("Enter website URL: ")
    store = build_index(url)

    while True:
        question = input("\nAsk a question (or type 'exit'): ")

        if question.lower() == "exit":
            break

        query_embedding = get_embedding(question)
        relevant_chunks = store.search(query_embedding, top_k=3)

        from agent import agent_response

        answer = agent_response(question, store)

        print("\n--- Answer ---\n")
        print(answer)