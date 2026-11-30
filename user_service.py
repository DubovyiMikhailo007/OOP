from project.task_9_10.errors import NotFoundError, UserNotFoundError
from project.task_9_10.repository import Repository


class UserService:
    """Works with users from a repository."""

    def __init__(self, repository: Repository):
        """Create a service."""
        self.repository = repository

    def get_user(self, user_id: int) -> str:
        """Return a user by id."""
        try:
            return self.repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error
