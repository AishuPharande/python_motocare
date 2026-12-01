from dataclasses import asdict
class Repository:
    collection = ''
    model = None
    def __init__(self, store): self.store = store
    def list(self): return [self.model(**r) for r in self.store.all(self.collection)]
    def get(self, id): return self.model(**self.store.get(self.collection, id))
    def add(self, obj): self.store.insert(self.collection, asdict(obj)); return obj
    def save(self, obj): self.store.update(self.collection, asdict(obj)); return obj
