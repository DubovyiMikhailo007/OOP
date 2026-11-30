from project.task_9_2.errors import ValidationError

MAX_AGE = 150


def is_correct_name(name) -> bool:
    """Check that the name is a non-empty string."""
    return isinstance(name, str) and bool(name.strip())


def is_correct_age(age) -> bool:
    """Check that the age is from 0 to 150."""
    return isinstance(age, int) and 0 <= age <= MAX_AGE


def is_correct_email(email) -> bool:
    """Check that the email has '@'."""
    return isinstance(email, str) and "@" in email


RULES = (
    ("name", is_correct_name, "can't be empty"),
    ("age", is_correct_age, "must be from 0 to 150"),
    ("email", is_correct_email, "must contain '@'"),
)


def collect_errors(data: dict) -> list[ValidationError]:
    """Return errors of all incorrect fields."""
    return [ValidationError(field, message)
            for field, is_correct, message in RULES
            if not is_correct(data.get(field))]


def validate_user(data: dict):
    """Raise the error of the first incorrect field."""
    errors = collect_errors(data)

    if errors:
        raise errors[0]
