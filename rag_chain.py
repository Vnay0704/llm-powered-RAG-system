from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

# -------------------------
# Load vector DB
# -------------------------
DB_PATH = "vectorstore"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.load_local(
    DB_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)
retriever = db.as_retriever(search_kwargs={"k": 3})

# -------------------------
# Prompt
# -------------------------
prompt = PromptTemplate(
    template="""
You are an academic teaching assistant.

Answer ONLY using the provided context.
Explain clearly and step by step.
If the answer is not present, say:
"This topic is not covered in the provided notes."

Context:
{context}

Question:
{question}

Answer:
""",
    input_variables=["context", "question"]
)

# -------------------------
# LLaMA 3
# -------------------------
llm = ChatOllama(
    model="phi3",
    temperature=0,
    num_predict=200
)

# -------------------------
# RAG Chain (modern way)
# -------------------------
rag_chain = (
    {
        "context": retriever,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
)

def ask_question(query: str):
    return rag_chain.invoke(query)
