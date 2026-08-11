from services.knowledge_loader import KnowledgeLoader
from services.search_engine import SearchEngine


class TradingBrain:
    def __init__(self):
        self.loader = KnowledgeLoader()
        self.lessons = self.loader.load()
        self.search_engine = SearchEngine(self.lessons)

    def search(self, query):
        return self.search_engine.search(query)