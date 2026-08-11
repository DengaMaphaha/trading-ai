import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "backend"))

from services.knowledge_loader import KnowledgeLoader
from services.embedding_service import EmbeddingService
from services.vector_store import VectorStore


print("=" * 60)
print("Loading lessons...")
print("=" * 60)

loader = KnowledgeLoader()
lessons = loader.load()

print(f"Loaded {len(lessons)} lessons")

print("\nLoading embedding model...")
embedder = EmbeddingService()

print("\nGenerating embeddings...")
embeddings = embedder.embed_documents(
    [lesson["content"] for lesson in lessons]
)

print("\nCreating vector database...")
store = VectorStore()

print("\nSaving lessons...")
store.add_documents(lessons, embeddings)

print("\nDatabase contains:")
print(store.count(), "documents")

print("\nTesting search...")

query = "How do I determine daily bias?"

query_embedding = embedder.embed_text(query)

results = store.search(query_embedding)

print("\nTop Results")

for metadata in results["metadatas"][0]:
    print(metadata["title"])