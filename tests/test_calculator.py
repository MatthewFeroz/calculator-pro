"""Tests for the REPL calculator and the program entry point.

User input is simulated by patching the built-in ``input`` function with a
queue of canned responses. An exception class placed in the queue is raised
instead of returned, which lets us simulate Ctrl-D (EOFError) and Ctrl-C
(KeyboardInterrupt).
"""

import builtins

import pytest

import main
from app.calculator import Calculator, ExitREPL


def feed_input(monkeypatch, responses):
    """Patch ``input`` so each call returns (or raises) the next response."""
    iterator = iter(responses)

    def fake_input(prompt=""):
        value = next(iterator)
        if isinstance(value, type) and issubclass(value, BaseException):
            raise value
        return value

    monkeypatch.setattr(builtins, "input", fake_input)


@pytest.fixture
def calc():
    return Calculator()


# --- direct unit tests of the small helpers ---------------------------------


def test_read_number_valid(calc, monkeypatch):
    feed_input(monkeypatch, ["42"])
    assert calc._read_number("n: ") == 42.0


def test_read_number_invalid_raises(calc, monkeypatch):
    feed_input(monkeypatch, ["abc"])
    with pytest.raises(ValueError, match="not a valid number"):
        calc._read_number("n: ")


def test_prompt_eof_raises_exitrepl(calc, monkeypatch):
    feed_input(monkeypatch, [EOFError])
    with pytest.raises(ExitREPL):
        calc._prompt("? ")


def test_prompt_keyboardinterrupt_raises_exitrepl(calc, monkeypatch):
    feed_input(monkeypatch, [KeyboardInterrupt])
    with pytest.raises(ExitREPL):
        calc._prompt("? ")


# --- full REPL runs ----------------------------------------------------------


def test_run_addition(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["add", "2", "3", "quit"])
    calc.run()
    out = capsys.readouterr().out
    assert "Welcome to Calculator Pro!" in out
    assert "Result: 5.0" in out
    assert "Goodbye!" in out


def test_run_each_operation(calc, monkeypatch, capsys):
    feed_input(
        monkeypatch,
        ["subtract", "10", "4", "multiply", "3", "3", "divide", "8", "2", "quit"],
    )
    calc.run()
    out = capsys.readouterr().out
    assert "Result: 6.0" in out
    assert "Result: 9.0" in out
    assert "Result: 4.0" in out


def test_run_quit_immediately(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["quit"])
    calc.run()
    assert "Goodbye!" in capsys.readouterr().out


def test_run_help_command(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["help", "quit"])
    calc.run()
    out = capsys.readouterr().out
    # Help text shows once at welcome and again after typing 'help'.
    assert out.count("Available operations") == 2


def test_run_empty_input_shows_help(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["", "quit"])
    calc.run()
    assert capsys.readouterr().out.count("Available operations") == 2


def test_run_invalid_operation(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["nonsense", "quit"])
    calc.run()
    assert "Invalid operation: 'nonsense'" in capsys.readouterr().out


def test_run_invalid_number(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["add", "abc", "quit"])
    calc.run()
    assert "is not a valid number" in capsys.readouterr().out


def test_run_division_by_zero(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["divide", "1", "0", "quit"])
    calc.run()
    assert "Cannot divide by zero" in capsys.readouterr().out


def test_run_eof_during_operation(calc, monkeypatch, capsys):
    feed_input(monkeypatch, [EOFError])
    calc.run()
    assert "Goodbye!" in capsys.readouterr().out


def test_run_keyboardinterrupt_during_operation(calc, monkeypatch, capsys):
    feed_input(monkeypatch, [KeyboardInterrupt])
    calc.run()
    assert "Goodbye!" in capsys.readouterr().out


def test_run_eof_while_reading_number(calc, monkeypatch, capsys):
    feed_input(monkeypatch, ["add", EOFError])
    calc.run()
    assert "Goodbye!" in capsys.readouterr().out


# --- entry point -------------------------------------------------------------


def test_main_starts_and_quits(monkeypatch, capsys):
    feed_input(monkeypatch, ["quit"])
    main.main()
    assert "Goodbye!" in capsys.readouterr().out
