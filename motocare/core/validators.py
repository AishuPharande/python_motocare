from decimal import Decimal, InvalidOperation
from motocare.core.exceptions import ValidationError

def required(value: str, label: str) -> str:
    value = str(value).strip()
    if not value:
        raise ValidationError(f'{label} cannot be empty')
    return value

def nonnegative(value, label: str) -> int:
    try:
        n = int(value)
    except (ValueError, TypeError):
        raise ValidationError(f'{label} must be a whole number') from None
    if n < 0: raise ValidationError(f'{label} cannot be negative')
    return n

def positive_money(value, label: str) -> Decimal:
    try:
        number = Decimal(str(value))
    except (ValueError, InvalidOperation):
        raise ValidationError(f'{label} must be a valid amount') from None
    if not number.is_finite() or number <= 0:
        raise ValidationError(f'{label} must be greater than zero')
    return number.quantize(Decimal('0.01'))
