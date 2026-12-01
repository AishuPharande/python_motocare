from motocare.repositories.base import Repository
from motocare.domain.appointment import Appointment
class AppointmentRepository(Repository):
    collection = 'appointments'
    model = Appointment
