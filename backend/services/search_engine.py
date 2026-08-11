from difflib import SequenceMatcher


class SearchEngine:
    def __init__(self, lessons):
        self.lessons = lessons

    def search(self, query):
        query = query.lower().strip()

        results = []

        for lesson in self.lessons:

            score = 0

            # Match title
            if query in lesson["title"].lower():
                score += 100

            # Match headings
            for heading in lesson["headings"]:
                if query in heading.lower():
                    score += 50

            # Match content
            if query in lesson["content"].lower():
                score += 25

            # Fuzzy title match
            similarity = SequenceMatcher(
                None,
                query,
                lesson["title"].lower()
            ).ratio()

            score += similarity * 20

            if score > 0:
                results.append((score, lesson))

        results.sort(key=lambda x: x[0], reverse=True)

        return results