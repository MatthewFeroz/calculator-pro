"""The interactive command-line calculator (REPL).

The :class:`Calculator` wires the arithmetic operations from
:mod:`app.operations` into a Read-Eval-Print Loop. Each piece of behavior
(prompting, parsing a number, looking up an operation) lives in its own
small method so the logic is easy to test and free of duplication (DRY).
"""

from app.operations import Addition, Subtraction, Multiplication, Division


class ExitREPL(Exception):
    """Raised internally to unwind the loop when the user wants to quit."""


class Calculator:
    """A REPL calculator supporting add, subtract, multiply and divide."""

    #: Words the user can type to leave the program.
    QUIT_WORDS = {"quit", "exit", "q"}
    #: Words that re-display the help text.
    HELP_WORDS = {"help", "h", ""}

    def __init__(self):
        # Map the operation name the user types to the object that performs it.
        self.operations = {
            "add": Addition(),
            "subtract": Subtraction(),
            "multiply": Multiplication(),
            "divide": Division(),
        }

    def _prompt(self, message: str) -> str:
        """Read one line of input, treating EOF/Ctrl-C as a request to quit."""
        try:
            return input(message).strip()
        except (EOFError, KeyboardInterrupt):
            raise ExitREPL

    def _read_number(self, message: str) -> float:
        """Prompt for a number and validate it, raising ValueError if invalid."""
        raw = self._prompt(message)
        try:
            return float(raw)
        except ValueError:
            raise ValueError(f"'{raw}' is not a valid number.")

    def _print_help(self) -> None:
        """Show the available operations and control words."""
        print("Available operations: add, subtract, multiply, divide")
        print("Type 'help' to see this message again, or 'quit' to exit.")

    def _print_welcome(self) -> None:
        """Greet the user and show the help text once at startup."""
        print("Welcome to Calculator Pro!")
        self._print_help()

    def run(self) -> None:
        """Run the Read-Eval-Print Loop until the user quits."""
        self._print_welcome()
        while True:
            try:
                choice = self._prompt(
                    "\nSelect operation (add, subtract, multiply, divide) or 'quit': "
                ).lower()

                if choice in self.QUIT_WORDS:
                    break
                if choice in self.HELP_WORDS:
                    self._print_help()
                    continue
                if choice not in self.operations:
                    print(f"Invalid operation: '{choice}'. Please choose a valid operation.")
                    continue

                a = self._read_number("Enter the first number: ")
                b = self._read_number("Enter the second number: ")
                result = self.operations[choice].execute(a, b)
            except ExitREPL:
                break
            except (ValueError, ZeroDivisionError) as error:
                print(f"Error: {error}")
                continue

            print(f"Result: {result}")

        print("Exiting calculator. Goodbye!")
