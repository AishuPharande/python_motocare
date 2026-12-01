from decimal import Decimal, ROUND_HALF_UP
CENT = Decimal('0.01')
def money(value) -> Decimal:
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)
def display(value) -> str:
    return f'₹{money(value):,.2f}'
