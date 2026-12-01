from dataclasses import dataclass, field
@dataclass
class Invoice:
    id: str
    job_id: str
    subtotal: str
    tax: str
    total: str
    paid: str = '0.00'
    issued_at: str = ''
    lines: list[dict] = field(default_factory=list)
