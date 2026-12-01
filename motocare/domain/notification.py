from dataclasses import dataclass
@dataclass
class Notification:
    id: str
    customer_id: str
    message: str
    created_at: str
