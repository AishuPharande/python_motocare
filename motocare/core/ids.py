from uuid import uuid4
class IdGenerator:
    def new(self, prefix: str) -> str:
        return f'{prefix}-{uuid4().hex[:8].upper()}'
