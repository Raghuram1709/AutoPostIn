from datetime import datetime
import dateparser

def normalize_date(data) ->str :

    weekdays = {
        "monday",
        "tuesday",
        "wednesday",
        "thursday",
        "friday",
        "saturday",
        "sunday"
    } 
    date_expression = data["date_expression"]
    time = data["time_expression"]
    words = date_expression.lower().split()
    if len(words) >= 2:
        if words[0] == "next" and words[1] in weekdays:
            return " ".join(words[1:])

    return f"{date_expression} at {time}"



def parse_user_datetime(
    data: object,
    *,
    timezone: str = "Asia/Kolkata",
    relative_base: datetime | None = None,
) -> datetime | None:

    settings = {
        "TIMEZONE": timezone,
        "RETURN_AS_TIMEZONE_AWARE": True,
        "PREFER_DATES_FROM": "future",
    }

    if relative_base is not None:
        settings["RELATIVE_BASE"] = relative_base

    normalize_result = normalize_date(data)
    result = dateparser.parse(
        normalize_result,
        settings=settings,
    )

    if result is None:
        print(f"Could not parse date: {data!r}")

    return result

