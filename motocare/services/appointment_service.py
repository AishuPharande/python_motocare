from motocare.domain.appointment import Appointment
from motocare.utils.dates import parse_schedule
from motocare.core.validators import required
class AppointmentService:
    def __init__(self, repo, vehicles, ids): self.repo, self.vehicles, self.ids = repo, vehicles, ids
    def book(self, vehicle_id, scheduled_for, reason):
        vehicle = self.vehicles.get(vehicle_id)
        return self.repo.add(Appointment(self.ids.new('APT'),vehicle.id,parse_schedule(scheduled_for),required(reason,'Reason')))
    def cancel(self, appointment_id):
        appt = self.repo.get(appointment_id)
        if appt.status != 'BOOKED': raise ValueError('Only booked appointments can be cancelled')
        appt.status = 'CANCELLED'; return self.repo.save(appt)
