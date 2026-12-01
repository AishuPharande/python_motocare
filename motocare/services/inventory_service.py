from motocare.domain.part import Part
from motocare.core.validators import required, positive_money, nonnegative
from motocare.core.exceptions import DuplicateError,InsufficientStockError
class InventoryService:
    def __init__(self, repo, ids, bus): self.repo, self.ids, self.bus = repo, ids, bus
    def add_part(self, sku, name, unit_price, stock, reorder_level=5):
        sku = required(sku,'SKU').upper()
        if any(p.sku == sku for p in self.repo.list()): raise DuplicateError('SKU already exists')
        part = Part(self.ids.new('PRT'), sku, required(name,'Name'), str(positive_money(unit_price,'Price')),nonnegative(stock,'Stock'),nonnegative(reorder_level,'Reorder level'))
        return self.repo.add(part)
    def restock(self, part_id, quantity):
        quantity = nonnegative(quantity,'Quantity')
        if quantity == 0: raise ValueError('Quantity must be positive')
        part = self.repo.get(part_id); part.stock += quantity; self.repo.save(part)
        self.bus.publish('audit', {'action':'RESTOCKED','entity_id':part.id,'quantity':quantity})
        return part
    def check(self, part_id, quantity):
        quantity = nonnegative(quantity,'Quantity')
        if quantity < 1: raise ValueError('Quantity must be positive')
        part = self.repo.get(part_id)
        if part.stock < quantity: raise InsufficientStockError(f'{part.sku}: only {part.stock} units in stock')
        return part
    def low_stock(self): return [p for p in self.repo.list() if p.stock <= p.reorder_level]
