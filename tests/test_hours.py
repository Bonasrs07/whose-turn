from datetime import datetime

import pytest

from hours import open_hours_between


@pytest.mark.parametrize(
    ("start", "end", "hours"),
    [
        ("2026-03-10T10:00", "2026-03-10T12:30", 2.5),  # the same morning
        ("2026-03-10T17:00", "2026-03-11T10:00", 2),  # over night
        ("2026-03-08T21:00", "2026-03-09T09:00", 0),  # Sunday night to Monday at nine
        ("2026-03-07T12:00", "2026-03-09T10:00", 2),  # Saturday closes at one
        ("2026-03-09T00:00", "2026-03-16T00:00", 49),  # a whole week
        ("2026-03-10T10:00", "2026-03-10T10:00", 0),
    ],
)
def test_only_open_hours_count(start, end, hours):
    assert open_hours_between(datetime.fromisoformat(start), datetime.fromisoformat(end)) == hours
