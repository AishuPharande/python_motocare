class InventoryReport:
    def __init__(self, parts): self.parts=parts
    def low_stock(self): return [p for p in self.parts.list() if p.stock<=p.reorder_level]
