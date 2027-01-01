from dataclasses import dataclass
from enum import Enum

from sympy import Expr, Integer, Mul, Pow, Symbol, cos, diff, exp, sin


class Misconception(str, Enum):
    POWER_RULE_MISSING_COEFFICIENT = "power_rule_missing_coefficient"
    POWER_RULE_UNCHANGED_EXPONENT = "power_rule_unchanged_exponent"
    CHAIN_RULE_MISSING_INNER = "chain_rule_missing_inner"
    PRODUCT_RULE_MULTIPLY_DERIVATIVES = "product_rule_multiply_derivatives"
    PRODUCT_RULE_MISSING_FIRST_TERM = "product_rule_missing_first_term"
    PRODUCT_RULE_MISSING_SECOND_TERM = "product_rule_missing_second_term"


@dataclass(frozen=True)
class BuggyCandidate:
    misconception: Misconception
    expression: Expr


def _power_rule_candidates(
    expression: Expr,
    variable: Symbol,
) -> list[BuggyCandidate]:
    if not isinstance(expression, Pow):
        return []

    base, exponent = expression.args

    if base != variable:
        return []

    if not isinstance(exponent, Integer):
        return []

    if exponent < 2:
        return []

    return [
        BuggyCandidate(
            misconception=Misconception.POWER_RULE_MISSING_COEFFICIENT,
            expression=variable ** (exponent - 1),
        ),
        BuggyCandidate(
            misconception=Misconception.POWER_RULE_UNCHANGED_EXPONENT,
            expression=exponent * variable**exponent,
        ),
    ]


def _chain_rule_candidates(
    expression: Expr,
    variable: Symbol,
) -> list[BuggyCandidate]:
    outer_derivatives = {
        sin: cos,
        cos: lambda inner: -sin(inner),
        exp: exp,
    }

    outer_derivative = outer_derivatives.get(expression.func)

    if outer_derivative is None:
        return []

    inner = expression.args[0]

    if not inner.has(variable):
        return []

    if diff(inner, variable) == 1:
        return []

    return [
        BuggyCandidate(
            misconception=Misconception.CHAIN_RULE_MISSING_INNER,
            expression=outer_derivative(inner),
        ),
    ]


def _product_rule_candidates(
    expression: Expr,
    variable: Symbol,
) -> list[BuggyCandidate]:
    if not isinstance(expression, Mul):
        return []

    if len(expression.args) != 2:
        return []

    u, v = expression.args

    if not u.has(variable) or not v.has(variable):
        return []

    du = diff(u, variable)
    dv = diff(v, variable)

    return [
        BuggyCandidate(
            misconception=Misconception.PRODUCT_RULE_MULTIPLY_DERIVATIVES,
            expression=du * dv,
        ),
        BuggyCandidate(
            misconception=Misconception.PRODUCT_RULE_MISSING_FIRST_TERM,
            expression=u * dv,
        ),
        BuggyCandidate(
            misconception=Misconception.PRODUCT_RULE_MISSING_SECOND_TERM,
            expression=du * v,
        ),
    ]


def generate_buggy_candidates(
    expression: Expr,
    variable: Symbol,
) -> list[BuggyCandidate]:
    candidates: list[BuggyCandidate] = []

    rule_generators = (
        _power_rule_candidates,
        _chain_rule_candidates,
        _product_rule_candidates,
    )

    for generator in rule_generators:
        candidates.extend(generator(expression, variable))

    return candidates
