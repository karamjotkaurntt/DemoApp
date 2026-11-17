"""Errors that the API reports to the caller."""


class ShopError(Exception):
    """A request the shop cannot fulfil, with the HTTP status to return."""

    def __init__(self, message: str, status: int = 400) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
