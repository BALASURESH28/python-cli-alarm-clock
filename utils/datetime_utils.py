from datetime import datetime, timedelta


def parse_time(time_string):

    try:
        hour, minute = map(int, time_string.split(":"))

        now = datetime.now()

        alarm_time = now.replace(
            hour=hour,
            minute=minute,
            second=0,
            microsecond=0
        )

        if alarm_time <= now:
            alarm_time += timedelta(days=1)

        return alarm_time

    except Exception:
        raise ValueError(
            "Invalid format. Expected HH:MM"
        )