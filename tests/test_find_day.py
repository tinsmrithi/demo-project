"""Tests for src/find_day.py."""

import datetime
import pytest

from src.find_day import parse_date, get_weekday, find_day, run


# --- parse_date ---

def test_parse_date_returns_date_when_iso_format():
    assert parse_date("2024-06-29") == datetime.date(2024, 6, 29)


def test_parse_date_returns_date_when_dmy_format():
    assert parse_date("29-06-2024") == datetime.date(2024, 6, 29)


def test_parse_date_raises_when_invalid_format():
    with pytest.raises(ValueError, match="Invalid date format"):
        parse_date("not-a-date")


# --- get_weekday ---

def test_get_weekday_returns_correct_name_when_valid_date():
    assert get_weekday(datetime.date(2024, 6, 29)) == "Saturday"


def test_get_weekday_raises_when_before_min_date():
    with pytest.raises(ValueError, match="before the minimum allowed date"):
        get_weekday(datetime.date(1899, 12, 31))


# --- find_day ---

def test_find_day_returns_weekday_when_iso_string():
    assert find_day("2024-06-29") == "Saturday"


def test_find_day_returns_weekday_when_dmy_string():
    assert find_day("29-06-2024") == "Saturday"


def test_find_day_raises_type_error_when_not_string():
    with pytest.raises(TypeError, match="date_str must be a string"):
        find_day(20240629)


# --- run ---

def test_run_prints_weekday_when_valid_date(capsys):
    run("2024-06-29")
    assert capsys.readouterr().out.strip() == "2024-06-29 falls on a Saturday."


def test_run_prints_error_when_invalid_date(capsys):
    run("not-a-date")
    assert capsys.readouterr().out.startswith("Error:")
