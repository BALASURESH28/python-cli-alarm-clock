import json
import os

from models.alarm import Alarm


class JsonStorage:

    FILE_NAME = "alarms.json"

    def load(self):
        if not os.path.exists(self.FILE_NAME):
            return []

        try:
            with open(self.FILE_NAME, "r") as file:
                data = json.load(file)

            return [Alarm.from_dict(item) for item in data]

        except Exception:
            print("Warning: alarms.json corrupted.")
            return []

    def save(self, alarms):
        with open(self.FILE_NAME, "w") as file:
            json.dump(
                [alarm.to_dict() for alarm in alarms],
                file,
                indent=4
            )