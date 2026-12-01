from motocare.repositories.base import Repository
from motocare.domain.warranty import Warranty
class WarrantyRepository(Repository):
    collection = 'warranties'
    model = Warranty
