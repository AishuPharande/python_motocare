from enum import Enum
class JobStatus(str, Enum):
    OPEN = 'OPEN'
    IN_PROGRESS = 'IN_PROGRESS'
    COMPLETED = 'COMPLETED'
    DELIVERED = 'DELIVERED'
class PaymentMethod(str, Enum):
    CASH = 'CASH'
    CARD = 'CARD'
    UPI = 'UPI'
