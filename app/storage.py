from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List
from uuid import UUID

from app.models import (
    DriverCreate,
    DriverRecord,
    RequestCreate,
    RequestRecord,
    UnitCreate,
    UnitRecord,
    UserCreate,
    UserRecord,
    VehicleCreate,
    VehicleRecord,
    Role,
)


class InMemoryStore:
    def __init__(self) -> None:
        self.requests: Dict[UUID, RequestRecord] = {}
        self.units: Dict[UUID, UnitRecord] = {}
        self.users: Dict[UUID, UserRecord] = {}
        self.vehicles: Dict[UUID, VehicleRecord] = {}
        self.drivers: Dict[UUID, DriverRecord] = {}
        self.default_super_admin_id = UUID("00000000-0000-0000-0000-000000000001")
        self._seed_default_super_admin()

    def _seed_default_super_admin(self) -> None:
        record = UserRecord(
            id=self.default_super_admin_id,
            name="Sistem Süper Yönetici",
            email="admin@aractalep.local",
            role=Role.SUPER_ADMIN,
            unit_id=None,
        )
        self.users[record.id] = record

    def create_request(self, payload: RequestCreate) -> RequestRecord:
        record = RequestRecord(
            requester_user_id=payload.requester_user_id,
            unit_id=payload.unit_id,
            needed_at=payload.needed_at,
            notes=payload.notes,
            requested_at=datetime.now(tz=timezone.utc).isoformat(),
        )
        self.requests[record.id] = record
        return record

    def list_requests(self) -> List[RequestRecord]:
        return list(self.requests.values())

    def get_request(self, request_id: UUID) -> RequestRecord:
        return self.requests[request_id]

    def update_request(self, record: RequestRecord) -> None:
        self.requests[record.id] = record

    def create_unit(self, payload: UnitCreate) -> UnitRecord:
        record = UnitRecord(name=payload.name, manager_user_id=payload.manager_user_id)
        self.units[record.id] = record
        return record

    def list_units(self) -> List[UnitRecord]:
        return list(self.units.values())

    def create_user(self, payload: UserCreate) -> UserRecord:
        record = UserRecord(
            name=payload.name,
            email=payload.email,
            role=payload.role,
            unit_id=payload.unit_id,
        )
        self.users[record.id] = record
        return record

    def list_users(self) -> List[UserRecord]:
        return list(self.users.values())

    def create_vehicle(self, payload: VehicleCreate) -> VehicleRecord:
        record = VehicleRecord(
            plate=payload.plate,
            model=payload.model,
            capacity=payload.capacity,
            active=payload.active,
        )
        self.vehicles[record.id] = record
        return record

    def list_vehicles(self) -> List[VehicleRecord]:
        return list(self.vehicles.values())

    def create_driver(self, payload: DriverCreate) -> DriverRecord:
        record = DriverRecord(
            name=payload.name,
            phone=payload.phone,
            active=payload.active,
        )
        self.drivers[record.id] = record
        return record

    def list_drivers(self) -> List[DriverRecord]:
        return list(self.drivers.values())


store = InMemoryStore()
