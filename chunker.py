def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    from scraper import scrape_website

    url = input("Enter website URL: ")
    content = scrape_website(url)

    chunks = chunk_text(content)

    print(f"\nTotal Chunks Created: {len(chunks)}")
    print("\n--- First Chunk Preview ---\n")
    print(chunks[0])