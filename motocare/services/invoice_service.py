from decimal import Decimal
from motocare.core.enums import JobStatus
from motocare.core.exceptions import InvalidStateError,DuplicateError
from motocare.core.money import money
from motocare.domain.invoice import Invoice
class InvoiceService:
    def __init__(self, repo, jobs, pricing, catalog, parts, ids, clock):
        self.repo,self.jobs,self.pricing,self.catalog,self.parts,self.ids,self.clock=repo,jobs,pricing,catalog,parts,ids,clock
    def create(self, job_id):
        job=self.jobs.get(job_id)
        if job.status not in (JobStatus.COMPLETED.value,JobStatus.DELIVERED.value): raise InvalidStateError('Complete job before invoicing')
        if any(inv.job_id==job_id for inv in self.repo.list()): raise DuplicateError('Job has an invoice already')
        quote=self.pricing.estimate(job)
        lines=[]
        for sid in job.service_ids:
            svc=self.catalog.get(sid); lines.append({'description':'Labor: '+svc.name,'quantity':1,'unit_price':svc.labor_price})
        for pid,qty in job.parts.items():
            part=self.parts.get(pid); lines.append({'description':'Part: '+part.name,'quantity':qty,'unit_price':part.unit_price})
        subtotal=money(Decimal(quote.labor)+Decimal(quote.parts))
        return self.repo.add(Invoice(self.ids.new('INV'),job.id,str(subtotal),quote.tax,quote.grand_total,issued_at=self.clock.now(),lines=lines))
