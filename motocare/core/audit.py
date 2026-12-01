"""Append-only audit sink. Records actions without storing personal secrets."""
import json
from motocare.core.clock import Clock
class AuditLog:
    def __init__(self, path, clock=None): self.path, self.clock = path, clock or Clock()
    def __call__(self, payload):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open('a', encoding='utf-8') as f:
            f.write(json.dumps({'at': self.clock.now(), **payload}) + '\n')
