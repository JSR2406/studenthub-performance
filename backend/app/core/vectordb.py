import chromadb
from chromadb.config import Settings
from app.core.config import settings

class VectorDB:
    def __init__(self):
        # Connect to ChromaDB running in Docker
        self.client = chromadb.HttpClient(host="vectordb", port=8000)
        self.collection = self.client.get_or_create_collection(name="knowledge_vault")

    def add_documents(self, documents: list, metadatas: list, ids: list):
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 5):
        return self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )

# Global instance
vectordb = VectorDB()
