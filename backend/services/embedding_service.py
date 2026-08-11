from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Converts text into vector embeddings using Sentence Transformers.
    """

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        print("Loading embedding model...")

        self.model = SentenceTransformer(model_name)

        print("Embedding model loaded.")

    def embed_text(self, text: str):
        """
        Convert a single piece of text into an embedding.
        """
        return self.model.encode(text).tolist()

    def embed_documents(self, documents):
        """
        Convert multiple documents into embeddings.
        """
        return self.model.encode(documents).tolist()