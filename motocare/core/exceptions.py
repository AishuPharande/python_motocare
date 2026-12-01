"""Domain-level errors translated to readable messages by the CLI."""
class MotoCareError(Exception): pass
class ValidationError(MotoCareError): pass
class NotFoundError(MotoCareError): pass
class DuplicateError(MotoCareError): pass
class InvalidStateError(MotoCareError): pass
class InsufficientStockError(MotoCareError): pass
