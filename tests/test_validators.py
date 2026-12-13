from decimal import Decimal
from app.validators import read_amount


def test_read_amount_valid(monkeypatch) -> None:
    """Verify that a valid amount is correctly returned."""
    monkeypatch.setattr("builtins.input", lambda _: "500.00")
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_invalid_text(monkeypatch) -> None:
    """Verify that invalid text is rejected and a valid amount is returned."""
    inputs = iter(["abc", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_negative(monkeypatch) -> None:
    """Verify that negative amounts are rejected."""
    inputs = iter(["-100", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_zero(monkeypatch) -> None:
    """Verify that zero amounts are rejected."""
    inputs = iter(["0", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_positive_infinity(monkeypatch) -> None:
    """Verify that positive infinity is rejected."""
    inputs = iter(["inf", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_negative_infinity(monkeypatch) -> None:
    """Verify that negative infinity is rejected."""
    inputs = iter(["-inf", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_nan(monkeypatch) -> None:
    """Verify that NaN values are rejected."""
    inputs = iter(["nan", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")


def test_read_amount_empty(monkeypatch) -> None:
    """Verify that empty inputs are rejected."""
    inputs = iter(["", "500.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = read_amount("Enter amount: ")
    assert result == Decimal("500.00")
