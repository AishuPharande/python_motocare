from motocare.repositories.base import Repository
from motocare.domain.vehicle import Vehicle
class VehicleRepository(Repository):
    collection = 'vehicles'
    model = Vehicle
