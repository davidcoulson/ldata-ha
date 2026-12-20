"""Shared test setup."""

from unittest.mock import AsyncMock, patch

import pytest


@pytest.fixture(autouse=True)
def _no_hot_reload():
    """Keep hot_reload.py out of the unit tests: they set entries up on a MagicMock hass,
    which it cannot listen on or run executor jobs with. It has its own tests upstream
    (davidcoulson/ha-hot-reload)."""
    with (
        patch("custom_components.ldata.hot_reload.async_register"),
        patch("custom_components.ldata.hot_reload.async_setup_entry_done", AsyncMock()),
        patch("custom_components.ldata.hot_reload.unload_entry_done"),
    ):
        yield
