# ingest.py
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Qdrant

def ingest_directory(path: str, collection_name: str):
    print(f"--- Ingesting from {path} into '{collection_name}' ---")
    loader = DirectoryLoader(path, glob="**/*.md" if "concepts" in path else "**/*.cpp", loader_cls=TextLoader)
    documents = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_documents(documents)
    
    embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

    
    Qdrant.from_documents(
        docs, embeddings, url="http://localhost:6333",
        collection_name=collection_name, force_recreate=True
    )
    print(f"--- Finished ingesting into '{collection_name}' ---")

if __name__ == "__main__":
    ingest_directory("./knowledge_base/concepts", "cpp_concepts")
    ingest_directory("./knowledge_base/examples", "cpp_examples")
    print("\n✅ Knowledge base ingestion complete.")