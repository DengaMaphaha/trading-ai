import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "backend"))

from services.embedding_service import EmbeddingService


service = EmbeddingService()

vector = service.embed_text("What is TGIF?")

print("=" * 60)
print("Embedding Generated")
print("=" * 60)

print(f"Vector Length : {len(vector)}")
print()
print("First 10 values:")
print(vector[:10])