# 🧠 Ollama RAG AI Agent with Streamlit

An **AI-powered website knowledge assistant** that can scrape a website, build a vector knowledge base, and answer questions using **Retrieval-Augmented Generation (RAG)** with a **local LLM (Ollama)**.

This project runs **fully locally** without paid APIs and provides an interactive **Streamlit chat interface**.

---

# 🚀 Features

* 🌐 Website scraping for knowledge extraction
* 🧩 Text chunking for efficient retrieval
* 🔢 Local embeddings using **nomic-embed-text**
* 📚 Vector search using **FAISS**
* 🤖 AI response generation using **llama3 (Ollama)**
* 💬 Interactive chat interface built with **Streamlit**
* 💾 Persistent vector database (FAISS saved to disk)
* 🔄 Automatic detection of website content changes
* 🎨 Modern chat UI with message bubbles

---

# 🧠 System Architecture

User Question
↓
Embedding Generation
↓
Vector Similarity Search (FAISS)
↓
Retrieve Relevant Website Chunks
↓
Send Context + Question to LLM (llama3)
↓
Generate Final Answer

---

# 🏗️ Project Structure

```
ollama-rag-agent/
│
├── app.py               # Streamlit web interface
├── agent.py             # Agent logic and tool usage
├── tools.py             # Website search tool
├── scraper.py           # Website scraping
├── chunker.py           # Text chunking
├── embedder.py          # Embedding generation
├── vector_store.py      # FAISS vector database
│
├── vector_data/         # Saved FAISS indexes
│
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

# ⚙️ Installation

### 1️⃣ Clone the Repository

```
git clone https://github.com/YOUR_USERNAME/ollama-rag-agent.git
cd ollama-rag-agent
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
```

Activate it:

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Install Ollama

Download from:

https://ollama.com

Pull required models:

```
ollama pull llama3
ollama pull nomic-embed-text
```

---

# ▶️ Running the Application

Run the Streamlit app:

```
streamlit run app.py
```

The app will open in your browser.

---

# 🧪 How It Works

1. Enter a **website URL** in the sidebar.
2. The system will:

   * Scrape website content
   * Split text into chunks
   * Convert chunks into embeddings
   * Store embeddings in a FAISS vector database
3. Ask questions in the chat interface.
4. The system retrieves relevant chunks and generates answers using **llama3**.

---

# 💡 Example Questions

* What is this website about?
* What services does the company offer?
* How do I install this software?
* What features are mentioned on the site?

---

# 📦 Technologies Used

* **Python**
* **Streamlit**
* **Ollama**
* **FAISS**
* **BeautifulSoup**
* **NumPy**

---

# 🔒 Offline AI

This system runs **completely locally**:

* No OpenAI API
* No internet-based LLMs
* Full privacy and control

---

# 🚀 Future Improvements

* Multi-page website crawling
* Support for PDF documents
* Autonomous AI agent tool selection
* Memory-based conversation
* Advanced caching using HTTP headers (ETag / Last-Modified)

---

# 👨‍💻 Author

Developed by **SRI SAAGAR GN**

If you found this project useful, please ⭐ the repository!

---
