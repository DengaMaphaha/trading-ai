import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "backend"))

from services.knowledge_loader import KnowledgeLoader
from services.chunking_service import ChunkingService


loader = KnowledgeLoader()
lessons = loader.load()

chunker = ChunkingService()

chunks = chunker.chunk_lessons(lessons)

print("=" * 60)
print("CHUNK TEST")
print("=" * 60)

print(f"Lessons : {len(lessons)}")
print(f"Chunks  : {len(chunks)}")

print("\nFirst 5 chunks:\n")

for chunk in chunks[:5]:
    print("=" * 40)
    print(f"Lesson  : {chunk['title']}")
    print(f"Heading : {chunk['heading']}")
    print(f"Length  : {len(chunk['text'].split())} words")