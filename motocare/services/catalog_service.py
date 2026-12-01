from motocare.domain.service_catalog import ServiceCatalogItem
from motocare.core.validators import required,positive_money,nonnegative
class CatalogService:
    def __init__(self, repo, ids): self.repo, self.ids = repo, ids
    def add(self, name, labor_price, estimated_minutes):
        minutes = nonnegative(estimated_minutes, 'Estimated minutes')
        if minutes == 0: raise ValueError('Estimated minutes must be positive')
        return self.repo.add(ServiceCatalogItem(self.ids.new('SVC'),required(name,'Name'),str(positive_money(labor_price,'Labor price')),minutes))
