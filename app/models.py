from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Role(str, Enum):
    SUPER_ADMIN = "super_admin"
    REQUESTER = "requester"
    UNIT_MANAGER = "unit_manager"
    ADMIN = "admin"
    DRIVER_MANAGEMENT = "driver_management"
    VIEWER = "viewer"


class RequestStatus(str, Enum):
    CREATED = "created"
    UNIT_APPROVED = "unit_approved"
    UNIT_REJECTED = "unit_rejected"
    ADMIN_APPROVED = "admin_approved"
    ADMIN_REJECTED = "admin_rejected"
    ASSIGNED = "assigned"
    COMPLETED = "completed"


class RequestCreate(BaseModel):
    requester_user_id: UUID
    unit_id: Optional[UUID] = None
    needed_at: Optional[str] = None
    notes: Optional[str] = None


class RequestRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    requester_user_id: UUID
    unit_id: Optional[UUID] = None
    status: RequestStatus = RequestStatus.CREATED
    requested_at: str
    needed_at: Optional[str] = None
    notes: Optional[str] = None
    driver_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None


class ApprovalDecision(str, Enum):
    APPROVED = "approved"
    REJECTED = "rejected"


class ApprovalRequest(BaseModel):
    decision: ApprovalDecision
    reason: Optional[str] = None


class AssignmentRequest(BaseModel):
    driver_id: UUID
    vehicle_id: UUID


class UnitCreate(BaseModel):
    name: str
    manager_user_id: Optional[UUID] = None


class UnitRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    manager_user_id: Optional[UUID] = None


class UserCreate(BaseModel):
    name: str
    email: str
    role: Role
    unit_id: Optional[UUID] = None


class UserRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    email: str
    role: Role
    unit_id: Optional[UUID] = None


class VehicleCreate(BaseModel):
    plate: str
    model: str
    capacity: Optional[int] = None
    active: bool = True


class VehicleRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    plate: str
    model: str
    capacity: Optional[int] = None
    active: bool = True


class DriverCreate(BaseModel):
    name: str
    phone: Optional[str] = None
    active: bool = True


class DriverRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    phone: Optional[str] = None
    active: bool = True
