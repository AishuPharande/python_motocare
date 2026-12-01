"""Strategy pattern: tax calculation can be swapped per business rules."""
from abc import ABC, abstractmethod
from decimal import Decimal
from motocare.core.money import money
from motocare.domain.estimate import Estimate
class TaxStrategy(ABC):
    @abstractmethod
    def tax(self, subtotal: Decimal) -> Decimal: ...
class FlatTax(TaxStrategy):
    def __init__(self, rate='0.18'): self.rate=Decimal(str(rate))
    def tax(self, subtotal): return money(subtotal*self.rate)
class ZeroTax(TaxStrategy):
    def tax(self, subtotal): return money(0)
class PricingService:
    def __init__(self, catalog, parts, tax_strategy=None): self.catalog,self.parts,self.tax_strategy=catalog,parts,tax_strategy or FlatTax()
    def estimate(self, job):
        labor=sum((Decimal(self.catalog.get(s).labor_price) for s in job.service_ids),Decimal('0'))
        parts=sum((Decimal(self.parts.get(pid).unit_price)*qty for pid,qty in job.parts.items()),Decimal('0'))
        subtotal=money(labor+parts); tax=self.tax_strategy.tax(subtotal)
        return Estimate(job.id,str(money(labor)),str(money(parts)),str(tax),str(money(subtotal+tax)))
