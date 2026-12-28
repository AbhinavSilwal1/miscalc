# MisCalc
**See beyond the wrong answer.**

MisCalc is a real-time calculus misconception tracker designed to help tutors identify likely mathematical misconceptions during tutoring sessions.

## Motivation
Traditional assessment tools indicate whether an answer is correct or incorrect, but often provide limited insight into the mathematical reasoning behind incorrect answers.

MisCalc aims to bridge this gap through symbolic mathematics and rule-based misconception detection.

## Planned Features
- Tutor-created sessions with custom questions
- Anonymous student participation using session codes
- Symbolic mathematical answer validation
- Rule-based misconception detection
- Real-time tutor dashboards
- Review queue for unclassified and ambiguous answers
- Differentiation and integration support

## Tech Stack
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- SymPy
- Jinja2
- HTMX
- WebSockets
- KaTeX
- pytest
- Docker

## Security and Design Principles
- Never evaluate untrusted mathematical input using eval, sympify, or parse_expr.
- Use restricted AST-based mathematical parsing.
- Enforce expression complexity and computation limits.
- Keep the mathematical engine independent of the web layer.
- Treat misconception classifications as hypotheses.
- Minimize student data collection.

## Getting Started
### Clone the repository
    git clone &lt;repository-url&gt;
    cd miscalc

### Create and activate a virtual environment
    python3 -m venv .venv
    source .venv/bin/activate

### Install dependencies
    python -m pip install -r requirements.txt

### Run the application
    uvicorn app.main:app --reload

### Run tests
    python -m pytest -v

## Development Status
MisCalc is currently in active development.

The initial milestone establishes the project structure, Python dependencies, FastAPI application, and automated testing foundation.

The diagnostic engine and tutoring features are not yet implemented.