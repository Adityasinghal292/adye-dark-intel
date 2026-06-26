"""Role-based access control."""
from enum import Enum


class Role(str, Enum):
    ADMIN = "admin"
    ANALYST = "analyst"
    READER = "reader"


ROLE_HIERARCHY = {Role.ADMIN: 3, Role.ANALYST: 2, Role.READER: 1}


def role_satisfies(have: str, need: Role) -> bool:
    try:
        return ROLE_HIERARCHY[Role(have)] >= ROLE_HIERARCHY[need]
    except (ValueError, KeyError):
        return False
