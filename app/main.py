from pathlib import Path
from uuid import UUID

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from app.auth import get_current_role, get_current_user_id
from app.models import (
    ApprovalDecision,
    ApprovalRequest,
    AssignmentRequest,
    DriverCreate,
    RequestCreate,
    RequestStatus,
    Role,
    UnitCreate,
    UserCreate,
    VehicleCreate,
)
from app.storage import store

app = FastAPI(title="Arac Talep API")


@app.get("/bootstrap/admin")
def bootstrap_admin(role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return {
        "id": str(store.default_super_admin_id),
        "email": "admin@aractalep.local",
        "role": "super_admin",
        "note": "Varsayılan süper yönetici kullanıcısı",
    }


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    index_path = Path(__file__).resolve().parent.parent / "web" / "index.html"
    return HTMLResponse(index_path.read_text(encoding="utf-8"))


def require_role(current: Role, allowed: set[Role]) -> None:
    if current not in allowed:
        raise HTTPException(status_code=403, detail="Insufficient role")


@app.post("/requests")
def create_request(
    payload: RequestCreate,
    role: Role = Depends(get_current_role),
    user_id: UUID = Depends(get_current_user_id),
):
    require_role(role, {Role.REQUESTER, Role.SUPER_ADMIN})
    if role == Role.REQUESTER and payload.requester_user_id != user_id:
        raise HTTPException(status_code=403, detail="Requester mismatch")
    return store.create_request(payload)


@app.get("/requests")
def list_requests(
    role: Role = Depends(get_current_role),
    user_id: UUID = Depends(get_current_user_id),
):
    require_role(
        role,
        {
            Role.REQUESTER,
            Role.UNIT_MANAGER,
            Role.ADMIN,
            Role.DRIVER_MANAGEMENT,
            Role.SUPER_ADMIN,
            Role.VIEWER,
        },
    )
    records = store.list_requests()
    if role == Role.VIEWER:
        return [record for record in records if record.status == RequestStatus.ASSIGNED]
    if role == Role.REQUESTER:
        return [record for record in records if record.requester_user_id == user_id]
    return records


@app.get("/requests/{request_id}")
def get_request(request_id: UUID, role: Role = Depends(get_current_role)):
    require_role(
        role,
        {
            Role.REQUESTER,
            Role.UNIT_MANAGER,
            Role.ADMIN,
            Role.DRIVER_MANAGEMENT,
            Role.SUPER_ADMIN,
            Role.VIEWER,
        },
    )
    try:
        record = store.get_request(request_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Request not found") from exc
    if role == Role.VIEWER and record.status != RequestStatus.ASSIGNED:
        raise HTTPException(status_code=403, detail="Viewer access denied")
    return record


@app.post("/requests/{request_id}/unit-approval")
def unit_approval(
    request_id: UUID,
    payload: ApprovalRequest,
    role: Role = Depends(get_current_role),
):
    require_role(role, {Role.UNIT_MANAGER, Role.SUPER_ADMIN})
    try:
        record = store.get_request(request_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Request not found") from exc

    if record.status in {RequestStatus.ADMIN_APPROVED, RequestStatus.ADMIN_REJECTED}:
        raise HTTPException(status_code=409, detail="Admin decision already made")

    if payload.decision == ApprovalDecision.APPROVED:
        record.status = RequestStatus.UNIT_APPROVED
    else:
        record.status = RequestStatus.UNIT_REJECTED

    store.update_request(record)
    return record


@app.post("/requests/{request_id}/admin-approval")
def admin_approval(
    request_id: UUID,
    payload: ApprovalRequest,
    role: Role = Depends(get_current_role),
):
    require_role(role, {Role.ADMIN, Role.SUPER_ADMIN})
    try:
        record = store.get_request(request_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Request not found") from exc

    if record.status in {RequestStatus.ADMIN_APPROVED, RequestStatus.ADMIN_REJECTED}:
        raise HTTPException(status_code=409, detail="Admin decision already made")

    if payload.decision == ApprovalDecision.APPROVED:
        record.status = RequestStatus.ADMIN_APPROVED
    else:
        record.status = RequestStatus.ADMIN_REJECTED

    store.update_request(record)
    return record


@app.post("/requests/{request_id}/assignment")
def assign_request(
    request_id: UUID,
    payload: AssignmentRequest,
    role: Role = Depends(get_current_role),
):
    require_role(role, {Role.DRIVER_MANAGEMENT, Role.SUPER_ADMIN})
    try:
        record = store.get_request(request_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Request not found") from exc

    if record.status != RequestStatus.ADMIN_APPROVED:
        raise HTTPException(
            status_code=409,
            detail="Admin approval required before assignment",
        )

    record.driver_id = payload.driver_id
    record.vehicle_id = payload.vehicle_id
    record.status = RequestStatus.ASSIGNED
    store.update_request(record)
    return record


@app.post("/units")
def create_unit(payload: UnitCreate, role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.create_unit(payload)


@app.get("/units")
def list_units(role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.list_units()


@app.post("/users")
def create_user(payload: UserCreate, role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.create_user(payload)


@app.get("/users")
def list_users(role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.list_users()


@app.post("/vehicles")
def create_vehicle(payload: VehicleCreate, role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.create_vehicle(payload)


@app.get("/vehicles")
def list_vehicles(role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.list_vehicles()


@app.post("/drivers")
def create_driver(payload: DriverCreate, role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.create_driver(payload)


@app.get("/drivers")
def list_drivers(role: Role = Depends(get_current_role)):
    require_role(role, {Role.SUPER_ADMIN})
    return store.list_drivers()
