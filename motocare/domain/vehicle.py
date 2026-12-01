from dataclasses import dataclass
@dataclass
class Vehicle:
    id: str
    customer_id: str
    registration: str
    brand: str
    model: str
    year: int
