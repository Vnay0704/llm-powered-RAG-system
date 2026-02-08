# LLM-Powered RAG System for PDF Documents

This project is a **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDF documents and ask questions using a Large Language Model (LLM).  
The system retrieves relevant content from the documents and generates accurate, context-aware responses.

The application follows **privacy-first design principles**, ensuring documents are processed locally and never used for model training.

---

## 🚀 Features

- Upload and query PDF documents
- Semantic search using FAISS vector database
- Local LLM inference using Ollama
- Streamlit-based interactive UI
- Modular ingestion and retrieval pipeline
- Data-safe GitHub setup (no PDFs or embeddings committed)

---

## 🏗️ Architecture

PDF → Text Extraction → Chunking → Embeddings → FAISS Vector Store
↓
Retriever + LLM
↓
Answer Output


---

## 🧠 Tech Stack

- Python
- LangChain
- FAISS
- Sentence Transformers
- Ollama (LLaMA 3 / Phi-3)
- Streamlit

---

## 📁 Project Structure

LLM_POWERED_RAG/
├── app.py # Streamlit UI
├── ingest.py # PDF ingestion & embedding logic
├── rag_chain.py # Retrieval + LLM logic
├── data/ # PDF storage (ignored in Git)
│ └── .gitkeep
├── vectorstore/ # FAISS embeddings (ignored in Git)
│ └── .gitkeep
├── requirements.txt
├── README.md
├── .gitignore


---

## ⚙️ Setup Instructions

### 1️⃣ Create virtual environment
```bash
python -m venv venv
Activate (Windows):

venv\Scripts\activate
2️⃣ Install dependencies
pip install -r requirements.txt
3️⃣ Pull LLM model
ollama pull llama3
# OR
ollama pull phi3
4️⃣ Add PDFs
Place PDF files inside the data/ folder.

5️⃣ Ingest documents
python ingest.py
6️⃣ Run the application
streamlit run app.py
🔐 Data Privacy
All PDFs are processed locally

No data is sent to external APIs

No data is used for model training

PDFs and embeddings are excluded from version control

🧪 Supported Models
LLaMA 3 (higher quality)

Phi-3 (lighter and faster)

Switching models requires only a configuration change.

📌 Use Cases
Academic notes Q&A

Policy document analysis

Internal knowledge assistants

Research paper exploration

🧾 Future Enhancements
Multi-PDF upload

User-based document sessions

Cloud deployment

Authentication

Source citation highlighting

👨‍💻 Author
Built as a hands-on project demonstrating real-world usage of LLMs, vector databases, and privacy-aware AI systems.


---

# 4️⃣ SAFE Git Add Command (OPTIONAL)

When you **do want to commit later**, use this (copy-paste):

```bash
git add app.py ingest.py rag_chain.py requirements.txt README.md .gitignore data/.gitkeep vectorstore/.g