from project.task_7_5.drawable import Drawable


def render_all(items: list) -> list[str]:
    return [item.draw() for item in items if isinstance(item, Drawable)]
