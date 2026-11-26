"""Smart Calculator CLI for UCS 745 Cloud and DevOps Lab Assignment."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference a - b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float, precision: int = 2) -> float:
    """Return the quotient of a divided by b, rounded to fixed decimals."""
    if b == 0:
        raise ValueError("Error: Division by zero is undefined.")
    return round(a / b, precision)


def format_result(operation: str, a: float, b: float, result: float, precision: int = 2) -> str:
    """Format a calculation result with fixed decimal precision."""
    return f"[Result] {a} {operation} {b} = {result:.{precision}f}"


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
