"""Application startup and shutdown lifecycle hooks."""

from collections.abc import Callable
from pathlib import Path

from src.core.settings import get_settings


class LifecycleManager:
    """Manages ordered startup and shutdown callbacks."""

    def __init__(self) -> None:
        self._startup_hooks: list[Callable[[], None]] = []
        self._shutdown_hooks: list[Callable[[], None]] = []

    def on_startup(self, callback: Callable[[], None]) -> None:
        self._startup_hooks.append(callback)

    def on_shutdown(self, callback: Callable[[], None]) -> None:
        self._shutdown_hooks.append(callback)

    def startup(self) -> None:
        settings = get_settings()
        Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
        Path(settings.CHROMA_PERSIST_DIR).mkdir(parents=True, exist_ok=True)
        for hook in self._startup_hooks:
            hook()

    def shutdown(self) -> None:
        for hook in reversed(self._shutdown_hooks):
            hook()


lifecycle_manager = LifecycleManager()
