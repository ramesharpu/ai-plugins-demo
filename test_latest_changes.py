import pytest
from demo import add, subtract, multiply, divide


# --------------------
# ADD TESTS
# --------------------

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (-1, -2, -3),
    (-1, 1, 0),
    (0, 0, 0),
    (0, 5, 5),
    (5, 0, 5),
    (1.5, 2.5, 4.0),
    (1, 2.5, 3.5),
    (10**10, 10**10, 2 * 10**10),
])
def test_add_valid(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a,b", [
    ("1", 2),
    (None, 2),
    ([1], 2),
])
def test_add_invalid_types(a, b):
    with pytest.raises(TypeError):
        add(a, b)


# --------------------
# SUBTRACT TESTS
# --------------------

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (3, 5, -2),
    (-5, -3, -2),
    (0, 0, 0),
    (5, 0, 5),
    (0, 5, -5),
    (5.5, 2.5, 3.0),
    (10**10, 1, 10**10 - 1),
])
def test_subtract_valid(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize("a,b", [
    ("5", 3),
    (None, 1),
    ({}, 2),
])
def test_subtract_invalid_types(a, b):
    with pytest.raises(TypeError):
        subtract(a, b)


# --------------------
# MULTIPLY TESTS
# --------------------

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6),
    (-2, 3, -6),
    (-2, -3, 6),
    (0, 5, 0),
    (5, 0, 0),
    (2.5, 4, 10.0),
    (10**5, 10**5, 10**10),
])
def test_multiply_valid(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize("a,b", [
    ("2", 3),
    (None, 4),
    ([], 2),
])
def test_multiply_invalid_types(a, b):
    with pytest.raises(TypeError):
        multiply(a, b)


# --------------------
# DIVIDE TESTS
# --------------------

@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2),
    (5, 2, 2.5),
    (-6, 3, -2),
    (-6, -3, 2),
    (0, 5, 0),
    (5.0, 2.0, 2.5),
    (10**6, 10**3, 10**3),
])
def test_divide_valid(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


@pytest.mark.parametrize("a,b", [
    ("10", 2),
    (None, 1),
    ([], 3),
])
def test_divide_invalid_types(a, b):
    with pytest.raises(TypeError):
        divide(a, b)


# --------------------
# EDGE BEHAVIOR TESTS
# --------------------

def test_float_precision():
    result = divide(1, 3)
    assert pytest.approx(result, rel=1e-9) == 1/3


def test_commutativity_add():
    assert add(4, 5) == add(5, 4)


def test_commutativity_multiply():
    assert multiply(4, 5) == multiply(5, 4)


def test_non_commutativity_subtract():
    assert subtract(4, 5) != subtract(5, 4)


def test_non_commutativity_divide():
    assert divide(4, 5) != divide(5, 4)
