"""Safe dataclass conversion for JSON persistence."""
from dataclasses import asdict

def to_record(instance): return asdict(instance)
