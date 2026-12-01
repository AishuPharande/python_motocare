from motocare.repositories.base import Repository
from motocare.domain.customer import Customer
class CustomerRepository(Repository):
    collection = 'customers'
    model = Customer
