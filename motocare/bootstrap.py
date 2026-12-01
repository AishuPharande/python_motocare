"""Composition root (dependency injection without framework dependencies)."""
from motocare.core.config import DATA_DIR
from motocare.core.clock import Clock
from motocare.core.ids import IdGenerator
from motocare.core.events import EventBus
from motocare.core.audit import AuditLog
from motocare.repositories.json_store import JsonStore
from motocare.repositories.customers import CustomerRepository
from motocare.repositories.vehicles import VehicleRepository
from motocare.repositories.mechanics import MechanicRepository
from motocare.repositories.parts import PartRepository
from motocare.repositories.services import ServiceCatalogItemRepository
from motocare.repositories.jobs import ServiceJobRepository
from motocare.repositories.invoices import InvoiceRepository
from motocare.repositories.payments import PaymentRepository
from motocare.repositories.appointments import AppointmentRepository
from motocare.repositories.notifications import NotificationRepository
from motocare.repositories.warranties import WarrantyRepository
from motocare.services.customer_service import CustomerService
from motocare.services.vehicle_service import VehicleService
from motocare.services.mechanic_service import MechanicService
from motocare.services.catalog_service import CatalogService
from motocare.services.inventory_service import InventoryService
from motocare.services.appointment_service import AppointmentService
from motocare.services.job_service import JobService
from motocare.services.pricing_service import PricingService
from motocare.services.invoice_service import InvoiceService
from motocare.services.payment_service import PaymentService
from motocare.services.notification_service import NotificationService
from motocare.services.warranty_service import WarrantyService
from motocare.services.dashboard_service import DashboardService
from motocare.services.seed_service import SeedService

class App:
    def __init__(self, data_dir=None):
        self.store=JsonStore(data_dir or DATA_DIR)
        self.ids=IdGenerator(); self.clock=Clock(); self.bus=EventBus()
        self.bus.subscribe('audit',AuditLog(self.store.directory/'audit.jsonl',self.clock))
        self.customers=CustomerRepository(self.store); self.vehicles=VehicleRepository(self.store)
        self.mechanics=MechanicRepository(self.store); self.parts=PartRepository(self.store)
        self.catalog=ServiceCatalogItemRepository(self.store); self.jobs=ServiceJobRepository(self.store)
        self.invoices=InvoiceRepository(self.store); self.payments=PaymentRepository(self.store)
        self.appointments=AppointmentRepository(self.store); self.notifications=NotificationRepository(self.store)
        self.warranties=WarrantyRepository(self.store)
        self.customer_service=CustomerService(self.customers,self.ids,self.bus)
        self.vehicle_service=VehicleService(self.vehicles,self.customers,self.ids,self.bus)
        self.mechanic_service=MechanicService(self.mechanics,self.ids)
        self.catalog_service=CatalogService(self.catalog,self.ids)
        self.inventory_service=InventoryService(self.parts,self.ids,self.bus)
        self.appointment_service=AppointmentService(self.appointments,self.vehicles,self.ids)
        self.job_service=JobService(self.jobs,self.vehicles,self.mechanics,self.catalog,self.inventory_service,self.ids,self.clock,self.bus)
        self.pricing=PricingService(self.catalog,self.parts)
        self.invoice_service=InvoiceService(self.invoices,self.jobs,self.pricing,self.catalog,self.parts,self.ids,self.clock)
        self.payment_service=PaymentService(self.payments,self.invoices,self.ids,self.clock,self.bus)
        self.notification_service=NotificationService(self.notifications,self.ids,self.clock)
        self.warranty_service=WarrantyService(self.warranties,self.jobs,self.ids)
        self.dashboard=DashboardService(self.customers,self.vehicles,self.jobs,self.invoices,self.parts)
        self.seed_service=SeedService(self)
