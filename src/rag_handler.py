# rag_handler.py
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Qdrant
import qdrant_client

def search_knowledge_base(query: str, collection_name: str, k: int = 2):
    client = qdrant_client.QdrantClient(url="http://localhost:6333")
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = Qdrant(client, collection_name, embeddings)
    return vector_store.similarity_search(query, k=k)