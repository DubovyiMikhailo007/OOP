from project.task_10_9.employee import Employee


def sort_employees(items: list[Employee]) -> list[Employee]:
    """Sort by department, then by salary from the biggest."""
    return sorted(items, key=lambda item: (item.dept, -item.salary))


def group_by(items: list, key) -> dict:
    """Group items by the result of key()."""
    groups = {}

    for item in items:
        groups.setdefault(key(item), []).append(item)

    return groups


def top_n(items: list[Employee], n: int) -> list[Employee]:
    """Return n employees with the biggest salaries."""
    ranked = sorted(items, key=lambda item: item.salary, reverse=True)

    return ranked[:max(n, 0)]


def dept_totals(items: list[Employee]) -> dict[str, float]:
    """Return sum of salaries of every department."""
    groups = group_by(items, lambda item: item.dept)

    return {dept: sum(item.salary for item in employees)
            for dept, employees in groups.items()}
