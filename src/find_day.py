"""Day-of-week calculator for dates on or after 1900-01-01."""

import datetime
import logging

logger = logging.getLogger(__name__)

MIN_DATE = datetime.date(1900, 1, 1)


def parse_date(date_str: str) -> datetime.date:
    """Parse a date string in YYYY-MM-DD or DD-MM-YYYY format.

    Args:
        date_str: A date string in YYYY-MM-DD or DD-MM-YYYY format.

    Returns:
        A datetime.date object.

    Raises:
        TypeError: If date_str is not a string.
        ValueError: If the string cannot be parsed as a valid date.
    """
    if not isinstance(date_str, str):
        raise TypeError(f"date_str must be a string, got {type(date_str).__name__}.")
    for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.datetime.strptime(date_str.strip(), fmt).date()
        except ValueError:
            continue
    raise ValueError(
        f"Invalid date format '{date_str}'. Use YYYY-MM-DD or DD-MM-YYYY."
    )


def get_weekday(date: datetime.date) -> str:
    """Return the full weekday name for a given date.

    Args:
        date: A datetime.date object on or after 1900-01-01.

    Returns:
        The full English weekday name (e.g. 'Monday').

    Raises:
        ValueError: If the date is before 1900-01-01.
    """
    if date < MIN_DATE:
        raise ValueError(
            f"Date {date.isoformat()} is before the minimum allowed date "
            f"{MIN_DATE.isoformat()}."
        )
    weekday = date.strftime("%A")
    logger.debug("Date %s falls on a %s.", date.isoformat(), weekday)
    return weekday


def find_day(date_str: str) -> str:
    """Determine the weekday for a date string.

    Accepts YYYY-MM-DD or DD-MM-YYYY format. The date must be on or after
    1900-01-01.

    Args:
        date_str: A date string in YYYY-MM-DD or DD-MM-YYYY format.

    Returns:
        A human-readable string such as 'Monday'.

    Raises:
        ValueError: If the date cannot be parsed or is before 1900-01-01.
        TypeError: If date_str is not a string.
    """
    if not isinstance(date_str, str):
        raise TypeError(f"date_str must be a string, got {type(date_str).__name__}.")

    date = parse_date(date_str)
    return get_weekday(date)


def run(date_str: str) -> None:
    """Print the weekday for date_str, or an error message if invalid.

    Args:
        date_str: A date string in YYYY-MM-DD or DD-MM-YYYY format.
    """
    try:
        weekday = find_day(date_str)
        print(f"{date_str} falls on a {weekday}.")
    except (ValueError, TypeError) as exc:
        print(f"Error: {exc}")


def main() -> None:
    """Prompt the user for a date and print the corresponding weekday."""
    date_str = input("Enter a date (YYYY-MM-DD or DD-MM-YYYY): ").strip()
    run(date_str)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    main()
