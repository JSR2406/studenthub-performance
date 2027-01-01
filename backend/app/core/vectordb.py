"""No vector service is connected by the reviewer prototype."""
class VectorDB:
    def add_documents(self, documents, metadatas, ids):
        raise RuntimeError("Vector ingestion is unavailable")
    def query(self, query_text, n_results=5):
        raise RuntimeError("Vector retrieval is unavailable")

vectordb = VectorDB()
