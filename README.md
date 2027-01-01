# 📐 MisCalc
**See beyond the wrong answer.**

A real-time calculus misconception tracking platform designed to help tutors identify common mathematical mistakes and better understand student learning difficulties.

## 🧠 Overview

MisCalc was inspired by my experience as a STEM Tutor for Calculus at Georgia State University.

Unlike traditional assessment tools that simply classify answers as correct or incorrect, MisCalc uses symbolic mathematics and rule-based diagnosis to identify likely misconceptions behind incorrect student responses.

The project aims to provide tutors with a real-time dashboard where they can create custom calculus questions, collect anonymous student responses, and identify common misconception patterns during tutoring sessions.

MisCalc is currently in active development.

## 🚀 Features

### Mathematical Engine
- Symbolic differentiation using SymPy
- Mathematical expression tree analysis
- Symbolic answer equivalence checking
- Rule-based misconception detection
- Independent and extensible mathematical engine

### Misconception Detection
- Power rule errors
- Chain rule errors
- Product rule errors
- Detection of multiple possible misconceptions
- Classification of unmatched answers as unclassified

### Answer Classification
- **Correct:** Mathematically equivalent to the correct answer.
- **Misconception:** Matches a supported misconception rule.
- **Ambiguous:** Matches multiple misconception rules.
- **Unclassified:** Does not match any supported misconception rule.

## 🛠 Technologies Used

### Backend
- Python
- FastAPI
- SymPy

### Testing & Code Quality
- pytest
- HTTPX
- Ruff

## 📦 How To Run

### Clone the Repository
```bash
git clone https://github.com/AbhinavSilwal1/miscalc.git
cd miscalc
```

### Set Up the Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Start the Application
```bash
uvicorn app.main:app --reload
```

The application will be available at:
```text
http://localhost:8000
```

The FastAPI API documentation will be available at:
```text
http://localhost:8000/docs
```

## 💻 Mathematical Engine Usage
The mathematical engine can currently be used directly through Python.

```python
from sympy import Symbol, sin, cos

from app.engine.diagnose import diagnose_derivative

x = Symbol("x")

result = diagnose_derivative(
    sin(x**2),
    cos(x**2),
    x,
)

print(result.status.value)
print(result.correct_answer)
print([rule.value for rule in result.misconceptions])
```

Expected output:
```text
misconception
2*x*cos(x**2)
['chain_rule_missing_inner']
```

## 🔬 Testing

Run the complete test suite:
```bash
python -m pytest -v
```

The current test suite includes 36 passing automated tests covering the mathematical engine, misconception detection, answer classification, and FastAPI endpoints.

Check code quality and formatting:

```bash
ruff check .
ruff format --check .
```

## 📌 Development Status

- [x] Project initialization
- [x] Mathematical diagnosis engine
- [ ] Secure AST-based expression parser
- [ ] Database integration
- [ ] Tutor and session management
- [ ] Anonymous student participation
- [ ] Real-time tutor dashboard
- [ ] Misconception review system
- [ ] Integration misconception detection
- [ ] Docker deployment

The mathematical engine currently accepts trusted SymPy expressions and supports selected outermost derivative misconception patterns. Secure input parsing and broader mathematical coverage will be implemented in future development milestones.