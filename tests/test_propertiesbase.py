"""Tests for propertiesbase."""

import propertiesbase as pkg


def test_version():
    assert isinstance(pkg.__version__, str)
