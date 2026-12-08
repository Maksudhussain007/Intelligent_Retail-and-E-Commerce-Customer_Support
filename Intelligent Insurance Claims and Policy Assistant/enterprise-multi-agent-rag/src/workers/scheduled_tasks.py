"""Scheduled maintenance tasks and dead-letter handler."""


def cleanup_expired_caches() -> dict[str, str]:
    return {"status": "ok"}


def handle_dead_letter(task_name: str, payload: dict, error: str) -> dict:
    return {"task_name": task_name, "error": error, "status": "logged_to_dlq"}
