import argparse

from services.alarm_service import AlarmService
from scheduler.scheduler import Scheduler

service = AlarmService()


def main():
    parser = argparse.ArgumentParser(description="Python CLI Alarm Clock")

    subparsers = parser.add_subparsers(dest="command")

    set_parser = subparsers.add_parser("set")
    set_parser.add_argument("time")

    subparsers.add_parser("list")

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    subparsers.add_parser("start")

    args = parser.parse_args()

    if args.command == "set":
        alarm = service.create_alarm(args.time)
        print(f"Alarm created. ID={alarm.id}")

    elif args.command == "list":
        alarms = service.list_alarms()

        if not alarms:
            print("No alarms found.")
            return

        print(f"{'ID':<5}{'TIME':<25}{'STATUS'}")

        for alarm in alarms:
            print(
                f"{alarm.id:<5}"
                f"{alarm.alarm_time.strftime('%Y-%m-%d %H:%M'):<25}"
                f"{alarm.status}"
            )

    elif args.command == "delete":
        service.delete_alarm(args.id)
        print("Alarm deleted.")

    elif args.command == "start":
        Scheduler().run()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()