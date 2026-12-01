from datetime import datetime, timezone
class Clock:
    def now(self) -> str:
        return datetime.now(timezone.utc).isoformat(timespec='seconds')
