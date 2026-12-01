"""Observer pattern for in-process domain events."""
from collections import defaultdict
from typing import Callable
class EventBus:
    def __init__(self): self._listeners = defaultdict(list)
    def subscribe(self, name: str, fn: Callable): self._listeners[name].append(fn)
    def publish(self, name: str, payload: dict):
        for fn in self._listeners[name]: fn(payload)
