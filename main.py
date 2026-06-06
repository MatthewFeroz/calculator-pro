"""Command-line entry point for Calculator Pro.

Run with ``python main.py`` to start the interactive calculator.
"""

from app.calculator import Calculator


def main() -> None:
    """Create a calculator and start its REPL."""
    Calculator().run()


if __name__ == "__main__":  # pragma: no cover
    main()
