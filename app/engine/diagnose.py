from dataclasses import dataclass
from enum import Enum

from sympy import Expr, Symbol, diff, simplify

from app.engine.buggy import Misconception, generate_buggy_candidates


class DiagnosisStatus(str, Enum):
    CORRECT = "correct"
    MISCONCEPTION = "misconception"
    AMBIGUOUS = "ambiguous"
    UNCLASSIFIED = "unclassified"


@dataclass(frozen=True)
class DiagnosisResult:
    status: DiagnosisStatus
    correct_answer: Expr
    misconceptions: tuple[Misconception, ...] = ()


def expressions_equivalent(
    first: Expr,
    second: Expr,
) -> bool:
    if first == second:
        return True

    difference = simplify(first - second)

    return difference == 0


def diagnose_derivative(
    expression: Expr,
    student_answer: Expr,
    variable: Symbol,
) -> DiagnosisResult:
    correct_answer = diff(expression, variable)

    if expressions_equivalent(student_answer, correct_answer):
        return DiagnosisResult(
            status=DiagnosisStatus.CORRECT,
            correct_answer=correct_answer,
        )

    candidates = generate_buggy_candidates(expression, variable)

    matches: list[Misconception] = []

    for candidate in candidates:
        if expressions_equivalent(candidate.expression, correct_answer):
            continue

        if (
            expressions_equivalent(student_answer, candidate.expression)
            and candidate.misconception not in matches
        ):
            matches.append(candidate.misconception)

    if len(matches) == 1:
        status = DiagnosisStatus.MISCONCEPTION
    elif len(matches) > 1:
        status = DiagnosisStatus.AMBIGUOUS
    else:
        status = DiagnosisStatus.UNCLASSIFIED

    return DiagnosisResult(
        status=status,
        correct_answer=correct_answer,
        misconceptions=tuple(matches),
    )
