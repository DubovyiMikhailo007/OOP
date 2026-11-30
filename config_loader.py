from project.task_9_3.errors import ConfigError

MIN_PORT = 1
MAX_PORT = 65535


def load_port(config: dict) -> int:
    """Return the port from the config."""
    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("port", "is missing") from error
    except ValueError as error:
        raise ConfigError("port", "is not a number") from error

    if not MIN_PORT <= port <= MAX_PORT:
        raise ConfigError("port", "is out of range")

    return port
