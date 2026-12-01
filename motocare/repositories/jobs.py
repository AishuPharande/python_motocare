from motocare.repositories.base import Repository
from motocare.domain.job import ServiceJob
class ServiceJobRepository(Repository):
    collection = 'jobs'
    model = ServiceJob
