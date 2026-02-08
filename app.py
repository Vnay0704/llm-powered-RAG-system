import streamlit as st
from rag_chain import ask_question

st.set_page_config(
    page_title="PDF RAG (Ollama)",
    layout="centered"
)

st.title("📚 Information Extraction system")
st.caption("Powered by phi3 • Local RAG System")

query = st.text_input(
    "Ask a question from your uploaded pdf:",
    placeholder="e.g. Policy terms"
)

if query:
    with st.spinner("Thinking with LLaMA 3..."):
        response = ask_question(query)

    st.subheader("Answer")

    # Handle AIMessage safely
    if hasattr(response, "content"):
        st.write(response.content)
    else:
        st.write(response)

    st.markdown("---")
    st.caption("Answer generated using retrieved academic notes")
