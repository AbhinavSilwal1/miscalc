import pytest
from sympy import Integer, Symbol, cos, exp, sin

from app.engine.buggy import Misconception, generate_buggy_candidates

x = Symbol("x")


@pytest.mark.parametrize("exponent", [2, 3, 5, 10])
def test_power_rule_candidates(exponent):
    candidates = generate_buggy_candidates(x**exponent, x)

    results = {
        candidate.misconception: candidate.expression for candidate in candidates
    }

    assert len(candidates) == 2
    assert results[Misconception.POWER_RULE_MISSING_COEFFICIENT] == x ** (exponent - 1)
    assert (
        results[Misconception.POWER_RULE_UNCHANGED_EXPONENT] == exponent * x**exponent
    )


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        (sin(x**2), cos(x**2)),
        (cos(x**3), -sin(x**3)),
        (exp(3 * x), exp(3 * x)),
    ],
)
def test_chain_rule_candidates(expression, expected):
    candidates = generate_buggy_candidates(expression, x)

    assert len(candidates) == 1
    assert candidates[0].misconception == (Misconception.CHAIN_RULE_MISSING_INNER)
    assert candidates[0].expression == expected


def test_product_rule_candidates():
    candidates = generate_buggy_candidates(x**2 * sin(x), x)

    results = {
        candidate.misconception: candidate.expression for candidate in candidates
    }

    assert len(candidates) == 3
    assert results[Misconception.PRODUCT_RULE_MULTIPLY_DERIVATIVES] == 2 * x * cos(x)
    assert results[Misconception.PRODUCT_RULE_MISSING_FIRST_TERM] == x**2 * cos(x)
    assert results[Misconception.PRODUCT_RULE_MISSING_SECOND_TERM] == 2 * x * sin(x)


@pytest.mark.parametrize(
    "expression",
    [
        Integer(5),
        x,
        x + 1,
        sin(x),
        sin(x + 3),
        5 * x**2,
        x**-2,
        x * sin(x) * exp(x),
    ],
)
def test_unsupported_expressions_generate_no_candidates(expression):
    assert generate_buggy_candidates(expression, x) == []
