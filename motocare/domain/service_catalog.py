from dataclasses import dataclass
@dataclass
class ServiceCatalogItem:
    id: str
    name: str
    labor_price: str
    estimated_minutes: int
