"""Logging setup for the shop."""

import logging
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class ShopFormatter(logging.Formatter):
    """Log formatter that shows project files relative to the project root."""

    def formatException(self, ei) -> str:  # noqa: N802 (name set by logging)
        """Return the traceback with shortened project paths."""
        return super().formatException(ei).replace(f"{PROJECT_ROOT}{os.sep}", "")


def configure_logging(path: str) -> None:
    """Send all log records to the file at ``path``."""
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(
        ShopFormatter("%(asctime)s %(levelname)s %(name)s - %(message)s")
    )
    root = logging.getLogger()
    root.addHandler(handler)
    root.setLevel(logging.INFO)
