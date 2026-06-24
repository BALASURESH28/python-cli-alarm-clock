from storage.json_storage import JsonStorage


def test_load_empty():
    storage = JsonStorage()

    alarms = storage.load()

    assert isinstance(alarms, list)