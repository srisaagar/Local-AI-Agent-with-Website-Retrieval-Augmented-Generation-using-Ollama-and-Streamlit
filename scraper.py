import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Remove scripts and styles
    for script in soup(["script", "style"]):
        script.extract()

    text = soup.get_text(separator="\n")
    
    # Clean empty lines
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    
    return "\n".join(lines)


if __name__ == "__main__":
    url = input("Enter website URL: ")
    content = scrape_website(url)
    
    print("\n--- Scraped Content Preview ---\n")
    print(content[:1000])  # preview first 1000 characters