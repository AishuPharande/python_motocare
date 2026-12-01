"""Idempotent starter data, useful for workshops and live demonstrations."""
class SeedService:
    def __init__(self, app): self.app=app
    def seed(self):
        a=self.app
        if a.customers.list(): return False
        c1=a.customer_service.register('Asha Patil','9876543210','asha@example.com')
        c2=a.customer_service.register('Rahul Shah','9876543211')
        a.vehicle_service.register(c1.id,'MH12AB1234','Honda','Activa',2021)
        a.vehicle_service.register(c2.id,'MH12CD5678','Bajaj','Pulsar',2022)
        a.mechanic_service.hire('Prakash Rao','Engine')
        a.mechanic_service.hire('Meena Joshi','Electrical')
        a.catalog_service.add('General servicing',650,90)
        a.catalog_service.add('Brake inspection',350,45)
        a.catalog_service.add('Engine oil change',250,30)
        a.inventory_service.add_part('OIL-10W30','Engine Oil 10W30',420,25)
        a.inventory_service.add_part('BRK-PAD','Brake Pad Set',950,10)
        a.inventory_service.add_part('FLT-AIR','Air Filter',275,4)
        return True
