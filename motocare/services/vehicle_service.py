from motocare.domain.vehicle import Vehicle
from motocare.core.validators import required, nonnegative
from motocare.core.exceptions import DuplicateError
from datetime import datetime
class VehicleService:
    def __init__(self, repo, customers, ids, bus): self.repo, self.customers, self.ids, self.bus = repo, customers, ids, bus
    def register(self, customer_id, registration, brand, model, year):
        customer = self.customers.get(customer_id)
        reg = required(registration,'Registration').upper().replace(' ','')
        if any(v.registration == reg for v in self.repo.list()): raise DuplicateError('Registration already exists')
        year = nonnegative(year,'Year')
        if year < 1950 or year > datetime.now().year+1: raise ValueError('Invalid vehicle year')
        vehicle = self.repo.add(Vehicle(self.ids.new('VEH'), customer.id, reg, required(brand,'Brand'),required(model,'Model'),year))
        self.bus.publish('audit', {'action':'VEHICLE_CREATED','entity_id':vehicle.id})
        return vehicle
    def for_customer(self, customer_id): return [v for v in self.repo.list() if v.customer_id == customer_id]
