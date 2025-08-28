"""Pytest configuration for integration tests."""

import os

import pytest


def pytest_configure(config):
    """Configure pytest markers."""
    config.addinivalue_line(
        "markers",
        "integration: marks tests as integration tests (may require API access)",
    )
    config.addinivalue_line(
        "markers",
        "slow: marks tests as slow running",
    )


def pytest_collection_modifyitems(config, items):
    """Modify test collection to add markers and skip conditions."""
    # Add integration marker to all tests in integration/ directory
    for item in items:
        if "integration" in str(item.fspath):
            item.add_marker(pytest.mark.integration)

        # Skip integration tests if no API token is available
        if item.get_closest_marker("integration"):
            if not os.getenv("RESCALE_API_TOKEN"):
                item.add_marker(pytest.mark.skip(reason="RESCALE_API_TOKEN not set"))
