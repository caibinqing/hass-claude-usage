"""Verify small wobbles in the credit grant's reset time are suppressed."""

from custom_components.hass_claude_usage import _stabilize_reset_times

OLD = "2026-01-15T08:00:00+00:00"


def _stabilized(new_time):
    new = {"credit_reset_time": new_time}
    _stabilize_reset_times(new, {"credit_reset_time": OLD})
    return new["credit_reset_time"]


def test_credit_reset_jitter_keeps_previous_time():
    assert _stabilized("2026-01-15T07:59:57+00:00") == OLD


def test_genuine_credit_reset_is_reported():
    assert _stabilized("2026-02-15T08:00:00+00:00") == "2026-02-15T08:00:00+00:00"
