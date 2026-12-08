"""Lightweight dependency injection container."""

from collections.abc import Callable
from typing import Any


class DependencyContainer:
    """Registry for singleton and factory-scoped dependencies."""

    def __init__(self) -> None:
        self._singletons: dict[str, Any] = {}
        self._factories: dict[str, Callable[[], Any]] = {}

    def register_singleton(self, name: str, instance: Any) -> None:
        self._singletons[name] = instance

    def register_factory(self, name: str, factory: Callable[[], Any]) -> None:
        self._factories[name] = factory

    def resolve(self, name: str) -> Any:
        if name in self._singletons:
            return self._singletons[name]
        if name in self._factories:
            instance = self._factories[name]()
            self._singletons[name] = instance
            return instance
        raise KeyError(f"Dependency '{name}' is not registered.")

    def clear(self) -> None:
        self._singletons.clear()
        self._factories.clear()


container = DependencyContainer()
