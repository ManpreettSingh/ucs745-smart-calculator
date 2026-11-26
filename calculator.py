"""Smart Calculator CLI for UCS 745 Cloud and DevOps Lab Assignment."""

from datetime import datetime


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference a - b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b with strict validation."""
    if b == 0:
        raise ValueError("Audit Alert: Division by zero is not permitted.")
    return a / b


def format_result(operation: str, a: float, b: float, result: float) -> str:
    """Format a calculation result with a timestamp prefix for audit logs."""
    timestamp = datetime.now().strftime("%H:%M:%S")
    return f"[{timestamp}] {a} {operation} {b} = {result}"


def calculate(operation: str, a: float, b: float) -> float:
    """Dispatch the requested arithmetic operation."""
    ops = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    if operation not in ops:
        raise ValueError(f"Unsupported operation: {operation}")
    return ops[operation](a, b)


def main() -> None:
    """Run an interactive sample calculation demo."""
    samples = [
        ("+", 12, 8),
        ("-", 25, 9),
        ("*", 6, 7),
        ("/", 22, 7),
    ]
    print("=== Smart Calculator CLI ===")
    for op, x, y in samples:
        res = calculate(op, x, y)
        print(format_result(op, x, y, res))


if __name__ == "__main__":
    main()
