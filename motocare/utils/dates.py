from datetime import datetime
from motocare.core.exceptions import ValidationError

# def parse_schedule(value):
#     try: return datetime.strptime(value, '%Y-%m-%d %H:%M').isoformat(timespec='minutes')
#     except ValueError: raise ValidationError('Date must be YYYY-MM-DD HH:MM') from None


def parse_schedule(value):
    try:
        value = value.strip()

        parsed_date = datetime.strptime(
            value, '%Y-%m-%d %H:%M'
        )

        return parsed_date.strftime('%Y-%m-%d %H:%M')

    except ValueError:
        raise ValidationError(
            'Date must be YYYY-MM-DD HH:MM'
        ) from None