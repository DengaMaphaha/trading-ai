from pathlib import Path
import re


class KnowledgeLoader:
    def __init__(self, knowledge_path="knowledge"):
        self.knowledge_path = Path(knowledge_path)
        self.lessons = []

    def extract_headings(self, content):
        headings = []

        for line in content.splitlines():
            line = line.strip()

            if line.startswith("#"):
                heading = re.sub(r"^#+\s*", "", line)
                headings.append(heading)

        return headings

    def load(self):
        self.lessons.clear()

        for file in sorted(self.knowledge_path.rglob("*.md")):
            with open(file, "r", encoding="utf-8") as f:
                content = f.read()

            lesson = {
                "title": file.stem,
                "path": str(file),
                "content": content,
                "headings": self.extract_headings(content),
                "word_count": len(content.split())
            }

            self.lessons.append(lesson)

        return self.lessons