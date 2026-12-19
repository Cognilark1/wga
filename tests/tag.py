"""Explicit one-level tags, independent of achieved conformance."""

from collections.abc import Callable
from typing import Any, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def level(name: str) -> Callable[[F], F]:
    if name not in ("L0", "L1", "L2", "L3"):
        raise ValueError("unknown level")

    def tag(test: F) -> F:
        if hasattr(test, "wga_level"):
            raise ValueError("test already tagged")
        setattr(test, "wga_level", name)
        return test

    return tag
