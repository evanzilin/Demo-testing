import pytest
from sort import sort

def test_standard():
    assert sort(100, 100, 50, 10) == "STANDARD"

def test_bulky_volume():
    assert sort(100, 100, 100, 10) == "SPECIAL"

def test_bulky_dimension():
    assert sort(150, 10, 10, 5) == "SPECIAL"

def test_heavy():
    assert sort(50, 50, 50, 20) == "SPECIAL"

def test_rejected():
    assert sort(200, 200, 200, 25) == "REJECTED"

def test_invalid_input():
    with pytest.raises(ValueError):
        sort(-1, 10, 10, 5)