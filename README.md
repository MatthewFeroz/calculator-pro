# Calculator Pro

A robust command-line calculator built in Python using object-oriented
design, comprehensive tests, and continuous integration with **100% test
coverage enforced** by GitHub Actions.

This is an enhanced version of an earlier
[basic calculator](https://github.com/MatthewFeroz/calculator) project — it
adds an OOP architecture, input validation, a richer REPL, parameterized
tests, and coverage enforcement.

## Features

- **REPL interface** — a Read-Eval-Print Loop for continuous interaction.
- **Arithmetic operations** — addition, subtraction, multiplication, division.
- **Object-oriented design** — each operation is a subclass of an abstract
  `Operation` base class (polymorphism + the open/closed principle).
- **Input validation** — non-numeric input and unknown operations are
  rejected with clear messages.
- **Graceful error handling** — division by zero and invalid input never
  crash the program.
- **100% test coverage** — enforced locally and in CI.

## Project structure

```
calculator-pro/
├── app/
│   ├── operations/__init__.py   # Operation base class + Add/Sub/Mul/Div
│   └── calculator/__init__.py   # Calculator REPL
├── tests/
│   ├── test_operations.py       # parameterized operation tests
│   └── test_calculator.py       # REPL + entry-point tests
├── main.py                      # program entry point
├── requirements.txt
├── pytest.ini                   # test + coverage configuration
└── .github/workflows/ci.yml     # CI pipeline
```

## Setup

Requires Python 3.10+.

```bash
# 1. Clone and enter the project
git clone https://github.com/MatthewFeroz/calculator-pro.git
cd calculator-pro

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

Start the calculator:

```bash
python main.py
```

Example session:

```
Welcome to Calculator Pro!
Available operations: add, subtract, multiply, divide
Type 'help' to see this message again, or 'quit' to exit.

Select operation (add, subtract, multiply, divide) or 'quit': add
Enter the first number: 2
Enter the second number: 3
Result: 5.0

Select operation (add, subtract, multiply, divide) or 'quit': quit
Exiting calculator. Goodbye!
```

Commands: type an operation name (`add`, `subtract`, `multiply`, `divide`),
`help` to re-show the instructions, or `quit` (also `exit`/`q`) to leave.

## Running tests

```bash
pytest
```

`pytest.ini` is configured to measure coverage and **fail if coverage is
below 100%**, so a plain `pytest` run reproduces exactly what CI checks. To
see line-by-line coverage:

```bash
pytest --cov-report=term-missing
```

## Continuous Integration

Every push and pull request triggers
[`.github/workflows/ci.yml`](.github/workflows/ci.yml), which installs
dependencies and runs the test suite. The build **fails if any test fails or
coverage drops below 100%**.
