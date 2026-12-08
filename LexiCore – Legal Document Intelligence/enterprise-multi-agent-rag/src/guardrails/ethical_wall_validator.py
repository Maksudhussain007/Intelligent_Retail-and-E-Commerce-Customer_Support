"""Ethical-wall checks deny access when a user is on a matter conflict wall."""
def validate_ethical_wall(user_id: str, blocked_user_ids: set[str]) -> bool:
    return bool(user_id) and user_id not in blocked_user_ids
