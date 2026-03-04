import ollama
import numpy as np

def get_embedding(text):
    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )
    return response["embedding"]

if __name__ == "__main__":
    test_text = "This is a test sentence."
    embedding = get_embedding(test_text)
    print(f"Embedding length: {len(embedding)}")