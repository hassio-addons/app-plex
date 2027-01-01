"""What Plex Media Server needs to start."""

import pytest
from pytest_homeassistant_app import AppDefaults

PREFERENCES = """<?xml version="1.0" encoding="utf-8"?>
<Preferences FriendlyName="Test"/>
"""


@pytest.fixture
def app_defaults() -> AppDefaults:
    """It only starts without a claim code if it has been set up before."""
    return {
        "files": {"/data/Plex Media Server/Preferences.xml": PREFERENCES},
        # Plex only uses these when their features are on
        "ports": {"3005/tcp": None, "8324/tcp": None, "32469/tcp": None},
    }
