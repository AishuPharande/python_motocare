"""Context-manager guard for coherent stock/job mutations in a single process."""
from contextlib import contextmanager
from threading import RLock
_LOCK = RLock()
@contextmanager
def transaction():
    with _LOCK:
        yield
