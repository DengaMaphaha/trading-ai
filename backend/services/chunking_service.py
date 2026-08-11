import re


class ChunkingService:
    """
    Splits markdown lessons into semantic chunks based on headings.
    """

    def chunk_lesson(self, lesson):
        chunks = []

        current_heading = "Introduction"
        current_content = []

        lines = lesson["content"].splitlines()

        for line in lines:

            # Detect markdown headings
            if re.match(r"^#{1,6}\s+", line):

                # Save previous chunk
                if current_content:
                    chunks.append({
                        "title": lesson["title"],
                        "heading": current_heading,
                        "text": "\n".join(current_content).strip()
                    })

                current_heading = re.sub(r"^#{1,6}\s+", "", line).strip()
                current_content = []

            else:
                current_content.append(line)

        # Save final chunk
        if current_content:
            chunks.append({
                "title": lesson["title"],
                "heading": current_heading,
                "text": "\n".join(current_content).strip()
            })

        return chunks

    def chunk_lessons(self, lessons):
        all_chunks = []

        for lesson in lessons:
            all_chunks.extend(self.chunk_lesson(lesson))

        return all_chunks