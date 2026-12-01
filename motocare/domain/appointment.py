from dataclasses import dataclass
@dataclass
class Appointment:
    id: str
    vehicle_id: str
    scheduled_for: str
    reason: str
    status: str = 'BOOKED'
