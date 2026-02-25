# utils.py

from functools import wraps
from datetime import datetime


def track_access(func):
    """Logs method name, arguments, and timestamp."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().isoformat()
        print(
            f"[LOG] {timestamp} - Called {func.__name__} "
            f"with args={args[1:]}, kwargs={kwargs}"
        )
        return func(*args, **kwargs)

    return wrapper


def permission_check(required_role):
    """
    Closure that returns a decorator.
    Only allows execution if user_role matches required_role.
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_role = kwargs.get("user_role")

            if user_role != required_role:
                raise PermissionError(
                    f"Access denied. Required role: {required_role}"
                )

            return func(*args, **kwargs)

        return wrapper

    return decorator