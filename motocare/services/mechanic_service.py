from motocare.domain.mechanic import Mechanic
from motocare.core.validators import required
class MechanicService:
    def __init__(self, repo, ids): self.repo, self.ids = repo, ids
    def hire(self, name, specialty):
        return self.repo.add(Mechanic(self.ids.new('MEC'), required(name,'Name'),required(specialty,'Specialty')))
    def available(self): return [m for m in self.repo.list() if m.active]
