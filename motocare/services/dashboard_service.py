from decimal import Decimal
class DashboardService:
    def __init__(self, customers, vehicles, jobs, invoices, parts): self.customers,self.vehicles,self.jobs,self.invoices,self.parts=customers,vehicles,jobs,invoices,parts
    def metrics(self):
        invoices=self.invoices.list()
        return {'customers':len(self.customers.list()),'vehicles':len(self.vehicles.list()),'jobs':len(self.jobs.list()),
                'active_jobs':sum(j.status in ('OPEN','IN_PROGRESS') for j in self.jobs.list()),
                'invoiced':str(sum((Decimal(i.total) for i in invoices),Decimal(0))),
                'collected':str(sum((Decimal(i.paid) for i in invoices),Decimal(0))),
                'low_stock':sum(p.stock<=p.reorder_level for p in self.parts.list())}
