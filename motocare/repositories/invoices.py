from motocare.repositories.base import Repository
from motocare.domain.invoice import Invoice
class InvoiceRepository(Repository):
    collection = 'invoices'
    model = Invoice
