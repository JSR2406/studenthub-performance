"""Disabled until verified owner-scoped retrieval exists."""
class RAGService:
    async def ingest_text(self, text, metadata):
        raise RuntimeError("Knowledge ingestion is unavailable")
    async def search(self, query):
        raise RuntimeError("Knowledge retrieval is unavailable")

rag_service = RAGService()
