from dataclasses import dataclass
@dataclass
class Estimate:
    job_id: str
    labor: str
    parts: str
    tax: str
    grand_total: str
