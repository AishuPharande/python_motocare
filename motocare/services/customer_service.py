from motocare.domain.customer import Customer
from motocare.core.validators import required
from motocare.core.exceptions import DuplicateError
class CustomerService:
    def __init__(self, repo, ids, bus): self.repo, self.ids, self.bus = repo, ids, bus
    def register(self, name, phone, email=''):
        name, phone = required(name,'Name'), required(phone,'Phone')
        if not phone.isdigit() or not 10 <= len(phone) <= 15: raise ValueError('Phone must contain 10-15 digits')
        if any(x.phone == phone for x in self.repo.list()): raise DuplicateError('Phone already registered')
        customer = self.repo.add(Customer(self.ids.new('CUS'), name, phone, email.strip()))
        self.bus.publish('audit', {'action':'CUSTOMER_CREATED', 'entity_id':customer.id})
        return customer
    def search(self, query):
        q = query.casefold()
        return [x for x in self.repo.list() if q in x.name.casefold() or q in x.phone]
