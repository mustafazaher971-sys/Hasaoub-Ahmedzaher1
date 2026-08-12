import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any

class VectorStoreService:
    def __init__(self, collection_name: str = "documents_collection"):
        # إعداد ChromaDB ليشتغل في الميموري أو نحفظه على الديسك محلياً
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_document(self, doc_id: str, text: str, metadata: Dict[str, Any] = None):
        """
        إضافة نص جديد للـ Vector DB (ChromaDB هيولّد الـ Embeddings أوتوماتيك)
        """
        self.collection.add(
            documents=[text],
            metadatas=[metadata or {}],
            ids=[doc_id]
        )

    def search_similar(self, query_text: str, n_results: int = 3) -> Dict[str, Any]:
        """
        البحث عن أكثر النصوص تشابهاً مع نص الاستعلام
        """
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results

# Singleton Instance لاستخدامها عبر التطبيق
vector_store = VectorStoreService()