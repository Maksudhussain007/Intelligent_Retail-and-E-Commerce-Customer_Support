"""Timeout helpers for async and sync operations."""

import asyncio
from collections.abc import Awaitable, Callable
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from typing import Any, TypeVar

from src.core.exceptions import ExecutionTimeoutError

T = TypeVar("T")


async def run_with_timeout_async(
    coro: Awaitable[T], timeout_seconds: float, operation: str = "operation"
) -> T:
    """Await a coroutine with a strict timeout."""
    try:
        return await asyncio.wait_for(coro, timeout=timeout_seconds)
    except asyncio.TimeoutError as exc:
        raise ExecutionTimeoutError(
            f"{operation} timed out after {timeout_seconds:.1f}s"
        ) from exc


def run_with_timeout_sync(
    func: Callable[..., T],
    timeout_seconds: float,
    *args: Any,
    operation: str = "operation",
    **kwargs: Any,
) -> T:
    """Execute a synchronous callable in a worker thread with a timeout."""
    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(func, *args, **kwargs)
        try:
            return future.result(timeout=timeout_seconds)
        except FuturesTimeoutError as exc:
            raise ExecutionTimeoutError(
                f"{operation} timed out after {timeout_seconds:.1f}s"
            ) from exc
