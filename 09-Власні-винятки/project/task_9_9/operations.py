from project.task_9_9.result import Result


def safe_div(a: float, b: float) -> Result:
    """Divide a by b."""
    if b == 0:
        return Result.err("division by zero")

    return Result.ok(a / b)


def parse_int(s: str) -> Result:
    """Convert a string to an integer."""
    try:
        return Result.ok(int(s))
    except ValueError:
        return Result.err(f"not a number: {s}")
