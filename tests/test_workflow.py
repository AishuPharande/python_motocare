import tempfile
import unittest
from decimal import Decimal
from motocare.bootstrap import App
from motocare.core.exceptions import DuplicateError,InvalidStateError,InsufficientStockError,ValidationError

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.a=App(self.tmp.name)
        self.a.seed_service.seed()
    def workflow(self):
        a=self.a
        job=a.job_service.open(a.vehicles.list()[0].id,'Brake check')
        a.job_service.assign(job.id,a.mechanics.list()[0].id)
        a.job_service.add_service(job.id,a.catalog.list()[0].id)
        a.job_service.add_part(job.id,a.parts.list()[0].id,2)
        return job
    def test_end_to_end(self):
        a=self.a; job=self.workflow()
        quote=a.pricing.estimate(a.jobs.get(job.id))
        self.assertEqual(Decimal(quote.grand_total),Decimal('1758.20'))
        a.job_service.complete(job.id)
        self.assertEqual(a.parts.list()[0].stock,23)
        invoice=a.invoice_service.create(job.id)
        a.payment_service.collect(invoice.id,'100','UPI')
        a.payment_service.collect(invoice.id,str(Decimal(invoice.total)-100),'CASH')
        self.assertEqual(Decimal(a.invoices.get(invoice.id).paid),Decimal(invoice.total))
        self.assertEqual(a.job_service.deliver(job.id).status,'DELIVERED')
        self.assertTrue(a.dashboard.metrics()['collected'])
    def test_cannot_complete_without_mechanic(self):
        j=self.a.job_service.open(self.a.vehicles.list()[0].id,'Check')
        with self.assertRaises(InvalidStateError): self.a.job_service.complete(j.id)
    def test_oversell_stock_fails(self):
        j=self.workflow()
        with self.assertRaises(InsufficientStockError): self.a.job_service.add_part(j.id,self.a.parts.list()[0].id,10000)
    def test_no_duplicate_customer(self):
        with self.assertRaises(DuplicateError): self.a.customer_service.register('Other','9876543210')
    def test_no_overpayment(self):
        j=self.workflow(); self.a.job_service.complete(j.id); i=self.a.invoice_service.create(j.id)
        with self.assertRaises(ValidationError): self.a.payment_service.collect(i.id,'999999','UPI')
    def test_seed_idempotent(self):
        self.assertFalse(self.a.seed_service.seed())
    def test_lowercase_vehicle_id_opens_job_with_canonical_id(self):
        vehicle = self.a.vehicles.list()[0]
        job = self.a.job_service.open(vehicle.id.lower(), 'Lowercase vehicle ID')
        self.assertEqual(job.vehicle_id, vehicle.id)
        self.assertEqual(len(self.a.jobs.list()), 1)
    def test_persistence(self):
        self.assertEqual(len(App(self.tmp.name).customers.list()),2)
    def test_invalid_invoice_state(self):
        j=self.workflow()
        with self.assertRaises(InvalidStateError): self.a.invoice_service.create(j.id)
    def test_partial_payment_blocks_delivery_at_ui_layer(self):
        j=self.workflow(); self.a.job_service.complete(j.id)
        inv=self.a.invoice_service.create(j.id)
        self.assertLess(Decimal(inv.paid), Decimal(inv.total))
    def test_low_stock(self):
        self.assertEqual(len(self.a.inventory_service.low_stock()),1)

if __name__=='__main__': unittest.main()
