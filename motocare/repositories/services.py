from motocare.repositories.base import Repository
from motocare.domain.service_catalog import ServiceCatalogItem
class ServiceCatalogItemRepository(Repository):
    collection = 'services'
    model = ServiceCatalogItem
