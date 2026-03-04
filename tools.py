from embedder import get_embedding

def website_search(store, query):
    query_embedding = get_embedding(query)
    results = store.search(query_embedding, top_k=3)
    return "\n\n".join(results)