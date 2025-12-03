import uuid
from typing import List
import chromadb
from app.core.config import settings

class RAGService:
    def __init__(self):
        # Initialize persistent client
        self.client = chromadb.HttpClient(host=settings.VECTOR_DB_HOST, port=8000)
        self.collection = self.client.get_or_create_collection("knowledge_vault")

    async def ingest_text(self, text: str, metadata: dict):
        """
        Ingest text into the vector database.
        """
        doc_id = str(uuid.uuid4())
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id

    async def search(self, query: str) -> List[dict]:
        """
        Search for relevant documents.
        """
        results = self.collection.query(query_texts=[query], n_results=5)
        
        if not results['documents']:
            return []

        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        
        search_results = []
        for i in range(len(documents)):
            search_results.append({
                "content": documents[i],
                "metadata": metadatas[i]
            })
        return search_results

rag_service = RAGService()
