# ⚡ Production-Grade Multi-Document RAG System

A high-performance Retrieval-Augmented Generation (RAG) system built using Hybrid Search (BM25 + Vector), Reranking, Persistent ChromaDB, and ultra-fast Groq LPU inference with streaming responses.

---

## Screenshot

<img width="1919" height="1018" alt="Screenshot 2026-03-01 192924" src="https://github.com/user-attachments/assets/cc09eaf8-d945-4f30-a3f3-b94b80ff50fe" />
<img width="1918" height="866" alt="Screenshot 2026-03-01 192943" src="https://github.com/user-attachments/assets/4a79c486-c6a4-42b7-b021-685edeb5fd3f" />
<img width="1909" height="864" alt="Screenshot 2026-03-01 192955" src="https://github.com/user-attachments/assets/c655df29-a997-4e22-9eda-3c8f06b6e1aa" />


## 🚀 Features

- ✅ Multi-PDF Upload
- ✅ Automatic Text Chunking
- ✅ Hybrid Retrieval (BM25 + Vector Search)
- ✅ Reranking for Better Relevance
- ✅ Streaming LLM Responses
- ✅ Persistent Chroma Vector Database
- ✅ Authentication Layer
- ✅ Environment-Based Configuration
- ✅ Clean Streamlit Chat UI
- ✅ Docker-Ready (Optional)

---

## 🧠 Architecture

```
User
 ↓
Authentication
 ↓
Streamlit Chat UI
 ↓
Hybrid Retriever
   ├── BM25 (Keyword Search)
   ├── Chroma Vector Search
 ↓
Reranking
 ↓
Groq LLM (Streaming)
 ↓
Final Answer + Sources
```

---

## 📦 Tech Stack

- Python 3.11
- Streamlit
- LangChain 1.x
- ChromaDB
- Sentence Transformers (MiniLM)
- Groq API
- Rank-BM25
- Docker (optional)

---

## ⚙️ Local Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/multi-doc-rag.git
cd multi-doc-rag
```

---

### 2️⃣ Create Virtual Environment (Python 3.11)

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

Confirm version:

```bash
python --version
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Create Environment File

Create a file named `.env` in project root:

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

⚠️ Do NOT commit `.env` to GitHub.

---

### 5️⃣ Run Application

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

## 🔐 Default Login

```
Username: admin
Password: 1234
```

---

## 📂 Project Structure

```
multi-doc-rag/
│
├── app.py               # Main Streamlit app
├── retriever.py         # Hybrid Retriever (BM25 + Vector + Rerank)
├── auth.py              # Authentication logic
├── requirements.txt
├── .env.example
├── .gitignore
└── chroma_db/           # Persistent vector database
```

---

## 📊 How It Works

1. User uploads one or more PDF documents.
2. Documents are split into overlapping chunks.
3. Each chunk is converted into embeddings using MiniLM.
4. ChromaDB stores the vector representations persistently.
5. Hybrid retrieval combines:
   - BM25 keyword-based scoring
   - Vector similarity search
6. Results are reranked based on relevance.
7. Groq LLM generates streamed response using retrieved context.

---

## 🎯 Why Hybrid Retrieval?

Vector search captures semantic similarity.

BM25 captures exact keyword matches.

Combining both improves:
- Retrieval precision
- Context quality
- Reduces hallucination
- Better answer grounding

---

## ⚡ Performance

- Sub-second inference using Groq LPU
- Streaming token-by-token responses
- Persistent vector storage
- Low-latency document QA

---

## 🛡 Security Notes

- API keys stored in `.env`
- `.env` excluded via `.gitignore`
- Vector database not committed
- No hardcoded secrets

---

## 🧪 Future Improvements

- JWT-based Authentication
- Multi-user support
- Redis caching
- RAG evaluation metrics
- Cloud deployment (AWS / GCP)
- CI/CD pipeline

---

## 🏆 Resume Impact Statement

Built a production-grade hybrid RAG system combining BM25 + vector search with reranking and ultra-fast Groq inference, enabling low-latency multi-document question answering with streaming responses and persistent vector storage.

---

## 📄 License

MIT License
