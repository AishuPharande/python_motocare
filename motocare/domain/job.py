from dataclasses import dataclass, field
from motocare.core.enums import JobStatus
@dataclass
class ServiceJob:
    id: str
    vehicle_id: str
    complaint: str
    status: str = JobStatus.OPEN.value
    mechanic_id: str = ''
    service_ids: list[str] = field(default_factory=list)
    parts: dict[str,int] = field(default_factory=dict)
    created_at: str = ''
    completed_at: str = ''
    delivered_at: str = ''
