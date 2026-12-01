from dataclasses import dataclass
@dataclass
class Warranty:
    id: str
    job_id: str
    coverage_days: int
    notes: str
