import pytest

from bot.lab import venue


@pytest.fixture(autouse=True)
def _no_real_contract_sizes(monkeypatch):
    """Tests use made-up prices: real Coinbase contract sizes would make every made-up trade 'smaller than one
    contract'. Tests that check contract sizes set their own list (tests/test_venue.py)."""
    monkeypatch.setitem(venue._cache, "data", {b: {} for b in venue.FALLBACK})
    yield
