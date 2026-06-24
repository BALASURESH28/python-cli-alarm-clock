import time
from datetime import datetime

from services.alarm_service import AlarmService
from storage.json_storage import JsonStorage


class Scheduler:

    def __init__(self):
        self.storage = JsonStorage()
        self.service = AlarmService()

    def trigger_alarm(self, alarm):
        print("\n" + "*" * 40)
        print("ALARM!")
        print(f"Alarm ID: {alarm.id}")
        print("*" * 40)

        print("\a")

        action = input(
            "\n[s] Snooze 5 min\n[d] Dismiss\nChoice: "
        ).lower()

        if action == "s":
            self.service.snooze_alarm(alarm.id)

        else:
            self.service.dismiss_alarm(alarm.id)

    def run(self):
        print("Alarm Scheduler Running...")

        while True:
            alarms = self.storage.load()

            now = datetime.now()

            for alarm in alarms:

                if (
                    alarm.status == "ACTIVE"
                    and alarm.alarm_time <= now
                ):
                    self.trigger_alarm(alarm)

            time.sleep(1)
            