from rank_bm25 import BM25Okapi
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import numpy as np


class HybridRetriever:

    def __init__(self, documents):
        self.documents = documents
        self.texts = [doc.page_content for doc in documents]

        # BM25
        tokenized_corpus = [doc.split() for doc in self.texts]
        self.bm25 = BM25Okapi(tokenized_corpus)

        # Vector DB
        self.embedding = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding,
            persist_directory="./chroma_db"
        )

    def retrieve(self, query, k=5):

        tokenized_query = query.split()
        bm25_scores = self.bm25.get_scores(tokenized_query)

        vector_docs = self.vector_store.similarity_search(query, k=k)

        bm25_top_idx = np.argsort(bm25_scores)[-k:]
        bm25_docs = [self.documents[i] for i in bm25_top_idx]

        combined_docs = vector_docs + bm25_docs

        # Deduplicate
        unique_docs = {}
        for doc in combined_docs:
            unique_docs[doc.page_content] = doc

        combined_docs = list(unique_docs.values())

        # Rerank
        combined_docs.sort(
            key=lambda doc: len(set(query.split()) & set(doc.page_content.split())),
            reverse=True
        )

        return combined_docs[:k]