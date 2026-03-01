import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from retriever import HybridRetriever
from auth import login

load_dotenv()

# AUTH
if not login():
    st.stop()

st.set_page_config(page_title="Ultra RAG", layout="wide")
st.title("⚡ Production RAG System")

groq_api_key = os.getenv("GROQ_API_KEY")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files:

    documents = []

    for uploaded_file in uploaded_files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            loader = PyPDFLoader(tmp.name)
            documents.extend(loader.load())

    retriever = HybridRetriever(documents)

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=groq_api_key,
        temperature=0.2,
        streaming=True
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Chat UI
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask something..."):

        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        docs = retriever.retrieve(prompt, k=5)
        context = "\n\n".join([doc.page_content for doc in docs])

        final_prompt = f"""
Answer using ONLY the context below.
If not found say "I don't know."

Context:
{context}

Question:
{prompt}
"""

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            for chunk in llm.stream(final_prompt):
                full_response += chunk.content
                message_placeholder.markdown(full_response + "▌")

            message_placeholder.markdown(full_response)

        st.session_state.messages.append(
            {"role": "assistant", "content": full_response}
        )