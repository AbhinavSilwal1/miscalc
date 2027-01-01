import pytest
from sympy import Integer, Symbol, cos, exp, sin

from app.engine.buggy import Misconception
from app.engine.diagnose import (
    DiagnosisStatus,
    diagnose_derivative,
    expressions_equivalent,
)

x = Symbol("x")


def test_equivalent_expressions():
    first = 2 * x * (x + 1)
    second = 2 * x**2 + 2 * x

    assert expressions_equivalent(first, second)


def test_non_equivalent_expressions():
    assert not expressions_equivalent(x**2, x**3)


@pytest.mark.parametrize(
    ("expression", "answer"),
    [
        (x**5, 5 * x**4),
        (sin(x**2), 2 * x * cos(x**2)),
        (x**2 * sin(x), 2 * x * sin(x) + x**2 * cos(x)),
        (x**3 + x**2, x * (3 * x + 2)),
        (Integer(5), Integer(0)),
    ],
)
def test_correct_answers(expression, answer):
    result = diagnose_derivative(expression, answer, x)

    assert result.status == DiagnosisStatus.CORRECT
    assert result.misconceptions == ()
    assert expressions_equivalent(result.correct_answer, answer)


@pytest.mark.parametrize(
    ("expression", "answer", "expected"),
    [
        (
            x**5,
            x**4,
            Misconception.POWER_RULE_MISSING_COEFFICIENT,
        ),
        (
            x**5,
            5 * x**5,
            Misconception.POWER_RULE_UNCHANGED_EXPONENT,
        ),
        (
            sin(x**2),
            cos(x**2),
            Misconception.CHAIN_RULE_MISSING_INNER,
        ),
        (
            x**2 * sin(x),
            2 * x * cos(x),
            Misconception.PRODUCT_RULE_MULTIPLY_DERIVATIVES,
        ),
        (
            x**2 * sin(x),
            x**2 * cos(x),
            Misconception.PRODUCT_RULE_MISSING_FIRST_TERM,
        ),
        (
            x**2 * sin(x),
            2 * x * sin(x),
            Misconception.PRODUCT_RULE_MISSING_SECOND_TERM,
        ),
    ],
)
def test_known_misconceptions(expression, answer, expected):
    result = diagnose_derivative(expression, answer, x)

    assert result.status == DiagnosisStatus.MISCONCEPTION
    assert result.misconceptions == (expected,)


def test_ambiguous_answer():
    result = diagnose_derivative(x * exp(x), exp(x), x)

    assert result.status == DiagnosisStatus.AMBIGUOUS
    assert len(result.misconceptions) == 2
    assert Misconception.PRODUCT_RULE_MULTIPLY_DERIVATIVES in (result.misconceptions)

    omission_rules = {
        Misconception.PRODUCT_RULE_MISSING_FIRST_TERM,
        Misconception.PRODUCT_RULE_MISSING_SECOND_TERM,
    }

    assert len(omission_rules.intersection(result.misconceptions)) == 1


def test_unclassified_answer():
    result = diagnose_derivative(sin(x**2), x**3 + 7, x)

    assert result.status == DiagnosisStatus.UNCLASSIFIED
    assert result.misconceptions == ()


def test_correctness_takes_priority():
    result = diagnose_derivative(sin(x + 3), cos(x + 3), x)

    assert result.status == DiagnosisStatus.CORRECT
    assert result.misconceptions == ()


def test_unsupported_rule_can_still_have_correct_answer():
    result = diagnose_derivative(5 * x**2, 10 * x, x)

    assert result.status == DiagnosisStatus.CORRECT


def test_unsupported_rule_with_incorrect_answer():
    result = diagnose_derivative(5 * x**2, 5 * x, x)

    assert result.status == DiagnosisStatus.UNCLASSIFIED
    assert result.misconceptions == ()
