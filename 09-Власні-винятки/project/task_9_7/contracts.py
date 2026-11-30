from functools import wraps

from project.task_9_7.errors import ContractError


def requires(pred, msg: str):
    """Check a condition for arguments before the call."""
    def decorator(fn):
        """Wrap the function."""
        @wraps(fn)
        def wrapper(*args):
            """Check arguments and call the function."""
            if not pred(*args):
                raise ContractError(msg)

            return fn(*args)

        return wrapper

    return decorator


def ensures(pred, msg: str):
    """Check a condition for the result after the call."""
    def decorator(fn):
        """Wrap the function."""
        @wraps(fn)
        def wrapper(*args):
            """Call the function and check the result."""
            result = fn(*args)

            if not pred(result, *args):
                raise ContractError(msg)

            return result

        return wrapper

    return decorator
