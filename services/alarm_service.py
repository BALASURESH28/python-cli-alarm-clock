from datetime import datetime, timedelta

from models.alarm import Alarm
from storage.json_storage import JsonStorage
from utils.datetime_utils import parse_time


class AlarmService:

    def __init__(self):
        self.storage = JsonStorage()

    def create_alarm(self, time_string):
        alarms = self.storage.load()

        next_id = 1

        if alarms:
            next_id = max(a.id for a in alarms) + 1

        alarm_time = parse_time(time_string)

        alarm = Alarm(
            id=next_id,
            alarm_time=alarm_time
        )

        alarms.append(alarm)

        self.storage.save(alarms)

        return alarm

    def list_alarms(self):
        return self.storage.load()

    def delete_alarm(self, alarm_id):
        alarms = self.storage.load()

        alarms = [
            alarm
            for alarm in alarms
            if alarm.id != alarm_id
        ]

        self.storage.save(alarms)

    def dismiss_alarm(self, alarm_id):
        alarms = self.storage.load()

        for alarm in alarms:
            if alarm.id == alarm_id:
                alarm.status = "DISMISSED"

        self.storage.save(alarms)

    def snooze_alarm(self, alarm_id, minutes=5):
        alarms = self.storage.load()

        for alarm in alarms:
            if alarm.id == alarm_id:
                alarm.alarm_time += timedelta(minutes=minutes)

        self.storage.save(alarms)