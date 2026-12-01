from dataclasses import dataclass
@dataclass
class Payment:
    id: str
    invoice_id: str
    amount: str
    method: str
    paid_at: str
