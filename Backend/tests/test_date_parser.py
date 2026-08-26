import pytest
from app.services.schedule_service import schedule_service



@pytest.mark.parametrize(
    "date, time, expected",
    [
        (
            "August 10, 2026",
            "3:30 PM",
            "2026-08-10 15:30:00",
        ),
        (
            "December 25, 2026",
            "10:00 AM",
            "2026-12-25 10:00:00",
        ),
        (
            "January 1, 2027",
            "11:45 PM",
            "2027-01-01 23:45:00",
        ),
    ],
)
def test_get_date(date, time, expected):
    data = {
        "date_expression": date,
        "time_expression": time
    }
    

    result = schedule_service.schedule_post(data)

    assert result is not None
    assert result.strftime("%Y-%m-%d %H:%M:%S") == expected
