from motocare.repositories.base import Repository
from motocare.domain.payment import Payment
class PaymentRepository(Repository):
    collection = 'payments'
    model = Payment
