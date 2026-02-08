import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PDFPlumberLoader
# -------------------------
# Paths
# -------------------------
DATA_PATH = "data"          # where PDFs are stored
DB_PATH = "vectorstore"     # where embeddings will be saved

# -------------------------
# Debug checks
# -------------------------
print("📂 Working directory:", os.getcwd())

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError("❌ 'data' folder not found")

print("📄 PDFs found:", os.listdir(DATA_PATH))

# -------------------------
# Load PDFs
# -------------------------
documents = []

for file in os.listdir(DATA_PATH):
    if file.lower().endswith(".pdf"):
        print(f"➡️ Loading PDF: {file}")
        try:
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            pages = loader.load()

            for page in pages:
                page.metadata["source"] = file
                documents.append(page)

        except Exception as e:
            print(f"❌ Skipping {file} due to error: {e}")

if not documents:
    raise ValueError("❌ No PDF content loaded")

print(f"✅ Total pages loaded: {len(documents)}")

# -------------------------
# Chunk text
# -------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

chunks = text_splitter.split_documents(documents)
print(f"✂️ Total chunks created: {len(chunks)}")

# -------------------------
# Create embeddings (FREE)
# -------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -------------------------
# Store in FAISS
# -------------------------
db = FAISS.from_documents(chunks, embeddings)
db.save_local(DB_PATH)

print("🎉 Embeddings successfully saved in 'vectorstore/'")
