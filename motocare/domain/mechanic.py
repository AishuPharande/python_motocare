from dataclasses import dataclass
@dataclass
class Mechanic:
    id: str
    name: str
    specialty: str
    active: bool = True
