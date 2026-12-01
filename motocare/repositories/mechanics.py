from motocare.repositories.base import Repository
from motocare.domain.mechanic import Mechanic
class MechanicRepository(Repository):
    collection = 'mechanics'
    model = Mechanic
