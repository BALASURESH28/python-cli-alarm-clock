# ⏰ Python CLI Alarm Clock

A lightweight, cross-platform Alarm Clock application built entirely in Python.

This project demonstrates clean architecture, modular design, JSON persistence, scheduling, and command-line application development.

---

## Features

### Alarm Management

- Create alarms
- View alarms
- Delete alarms
- Snooze alarms
- Dismiss alarms

### Persistence

- JSON-based storage
- Alarms survive application restarts

### Scheduler

- Background monitoring
- 1-second polling interval
- Multiple alarms supported

### Cross Platform

- Windows
- Linux
- macOS

---

# Architecture

```text
+-------------------+
| CLI Interface     |
+---------+---------+
          |
          v
+-------------------+
| Command Handler   |
+---------+---------+
          |
          v
+-------------------+
| Alarm Service     |
+----+--------+-----+
     |        |
     |        |
     v        v
 Storage   Scheduler
  JSON      Engine
```

---

## Project Structure

```text
python-cli-alarm-clock/
│
├── main.py
├── alarms.json
│
├── models/
├── services/
├── scheduler/
├── storage/
├── utils/
└── tests/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/<username>/python-cli-alarm-clock.git
```

```bash
cd python-cli-alarm-clock
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

## Create Alarm

```bash
python main.py set 07:30
```

Output:

```text
Alarm created successfully.
Alarm ID: 1
```

---

## List Alarms

```bash
python main.py list
```

Output:

```text
ID   Time                Status
1    2026-06-25 07:30    ACTIVE
```

---

## Delete Alarm

```bash
python main.py delete 1
```

Output:

```text
Alarm deleted.
```

---

## Start Scheduler

```bash
python main.py start
```

Output:

```text
Alarm scheduler started...
```

---

## Snooze Alarm

When alarm triggers:

```text
**************************
        ALARM
**************************

[s] Snooze
[d] Dismiss
```

---

# Example Alarm JSON

```json
[
  {
    "id": 1,
    "time": "2026-06-25T07:30:00",
    "status": "ACTIVE"
  }
]
```

---

# Functional Requirements

| ID | Requirement |
|----|-------------|
| FR1 | Create Alarm |
| FR2 | List Alarms |
| FR3 | Delete Alarm |
| FR4 | Trigger Alarm |
| FR5 | Snooze Alarm |
| FR6 | Persist Alarms |
| FR7 | Background Monitoring |

---

# Non Functional Requirements

### Performance

- Supports 1000+ alarms
- Alarm detection within 1 second

### Reliability

- Corrupted JSON recovery
- Graceful shutdown

### Maintainability

- Modular architecture
- Separation of concerns

---

# Design Decisions

## Why JSON?

Advantages:

- No external dependencies
- Easy debugging
- Human-readable
- Perfect for small-scale CLI applications

## Why argparse?

Advantages:

- Standard library
- Easy command parsing
- No third-party dependency

## Why Dataclasses?

Advantages:

- Cleaner models
- Less boilerplate
- Readable code

---

# Scheduler Algorithm

```python
while True:
    alarms = load_alarms()

    now = datetime.now()

    for alarm in alarms:
        if alarm.status == "ACTIVE":
            if alarm.alarm_time <= now:
                trigger_alarm(alarm)

    sleep(1)
```

Time Complexity:

```text
O(n)
```

where:

```text
n = number of alarms
```

---

# Testing

Run all tests:

```bash
pytest
```

Run coverage:

```bash
pytest --cov
```

---

# Future Enhancements

- Recurring alarms
- Weekly alarms
- Alarm labels
- Desktop notifications
- Time zone support
- Natural language scheduling

Example:

```bash
python main.py set "tomorrow 7am"
```

---

# Technology Stack

| Component | Technology |
|------------|------------|
| Language | Python 3.10+ |
| CLI | argparse |
| Persistence | JSON |
| Models | dataclasses |
| Scheduling | datetime + threading |
| Testing | pytest |

---

