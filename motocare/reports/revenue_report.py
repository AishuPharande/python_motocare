from decimal import Decimal
from motocare.core.money import money
class RevenueReport:
    def __init__(self, invoices): self.invoices=invoices
    def build(self):
        rows=self.invoices.list()
        return {'invoice_count':len(rows),'billed':str(money(sum((Decimal(i.total) for i in rows),Decimal(0)))),'received':str(money(sum((Decimal(i.paid) for i in rows),Decimal(0)))),'due':str(money(sum((Decimal(i.total)-Decimal(i.paid) for i in rows),Decimal(0))))}
