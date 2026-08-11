import chromadb
from chromadb.config import Settings


class VectorStore:
    def __init__(self):
        self.client = chromadb.Client(
            Settings(anonymized_telemetry=False)
        )

        self.collection = self.client.get_or_create_collection(
            name="trading_knowledge"
        )

    def add_documents(self, lessons, embeddings):
        """
        Store lessons and their embeddings.
        """

        ids = []
        documents = []
        metadatas = []

        for i, lesson in enumerate(lessons):

            ids.append(f"lesson_{i}")

            documents.append(lesson["content"])

            metadatas.append({
                "title": lesson["title"],
                "path": lesson["path"]
            })

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(self, query_embedding, n_results=5):
        """
        Perform semantic search.
        """

        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

    def count(self):
        return self.collection.count()