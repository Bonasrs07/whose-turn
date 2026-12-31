"""A message sent on Sunday night is not late on Monday at nine."""

from datetime import datetime, time, timedelta

WEEKDAY = (time(9), time(18))
OPEN = {0: WEEKDAY, 1: WEEKDAY, 2: WEEKDAY, 3: WEEKDAY, 4: WEEKDAY, 5: (time(9), time(13))}  # closed on Sunday


def open_hours_between(start: datetime, end: datetime) -> float:
    total = timedelta()
    day = start.date()
    while day <= end.date():
        if day.weekday() in OPEN:
            opens, closes = (datetime.combine(day, hour, start.tzinfo) for hour in OPEN[day.weekday()])
            total += max(min(end, closes) - max(start, opens), timedelta())
        day += timedelta(days=1)
    return total.total_seconds() / 3600
