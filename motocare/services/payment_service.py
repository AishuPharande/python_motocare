from decimal import Decimal
from motocare.core.enums import PaymentMethod
from motocare.core.money import money
from motocare.core.exceptions import ValidationError
from motocare.core.validators import positive_money
from motocare.core.transaction import transaction
from motocare.domain.payment import Payment
class PaymentService:
    def __init__(self, repo, invoices, ids, clock, bus): self.repo,self.invoices,self.ids,self.clock,self.bus=repo,invoices,ids,clock,bus
    def collect(self, invoice_id, amount, method):
        with transaction():
            inv=self.invoices.get(invoice_id)
            amount=positive_money(amount,'Payment')
            try: method=PaymentMethod(method.upper()).value
            except ValueError: raise ValidationError('Method must be CASH, CARD or UPI') from None
            remaining=money(Decimal(inv.total)-Decimal(inv.paid))
            print(remaining)
            if amount > remaining: raise ValidationError(f'Payment exceeds balance {remaining}')
            payment=Payment(self.ids.new('PAY'),invoice_id,str(amount),method,self.clock.now())
            self.repo.add(payment)
            inv.paid=str(money(Decimal(inv.paid)+amount)); self.invoices.save(inv)
            self.bus.publish('audit',{'action':'PAYMENT_RECEIVED','entity_id':payment.id,'invoice_id':inv.id})
            return payment
    def outstanding(self): return [i for i in self.invoices.list() if Decimal(i.total)>Decimal(i.paid)]
