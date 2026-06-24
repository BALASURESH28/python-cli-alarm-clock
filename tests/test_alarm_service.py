from services.alarm_service import AlarmService


def test_create_alarm():
    service = AlarmService()

    alarm = service.create_alarm("23:59")

    assert alarm.id > 0
    assert alarm.status == "ACTIVE"