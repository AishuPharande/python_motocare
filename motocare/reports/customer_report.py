from collections import Counter
class CustomerReport:
    def __init__(self, vehicles): self.vehicles=vehicles
    def vehicles_per_customer(self): return dict(Counter(v.customer_id for v in self.vehicles.list()))
