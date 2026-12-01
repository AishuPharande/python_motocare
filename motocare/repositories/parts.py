from motocare.repositories.base import Repository
from motocare.domain.part import Part
class PartRepository(Repository):
    collection = 'parts'
    model = Part
