from dataclasses import dataclass
@dataclass
class Part:
    id: str
    sku: str
    name: str
    unit_price: str
    stock: int
    reorder_level: int = 5
