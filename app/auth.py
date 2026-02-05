from uuid import UUID

from fastapi import Header, HTTPException

from app.models import Role


def get_current_role(x_role: str | None = Header(default=None)) -> Role:
    if x_role is None:
        raise HTTPException(status_code=401, detail="X-Role header is required")
    try:
        return Role(x_role)
    except ValueError as exc:
        raise HTTPException(status_code=403, detail="Invalid role") from exc


def get_current_user_id(x_user_id: str | None = Header(default=None)) -> UUID:
    if x_user_id is None:
        raise HTTPException(status_code=401, detail="X-User-Id header is required")
    try:
        return UUID(x_user_id)
    except ValueError as exc:
        raise HTTPException(status_code=403, detail="Invalid user id") from exc
