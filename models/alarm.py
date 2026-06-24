from dataclasses import dataclass
from datetime import datetime


@dataclass
class Alarm:
    id: int
    alarm_time: datetime
    status: str = "ACTIVE"

    def to_dict(self):
        return {
            "id": self.id,
            "alarm_time": self.alarm_time.isoformat(),
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        return Alarm(
            id=data["id"],
            alarm_time=datetime.fromisoformat(data["alarm_time"]),
            status=data["status"]
        )