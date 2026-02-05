# Veri Modeli (Öneri)

## Tablo/Koleksiyonlar

### users
- id
- name
- email
- role (super_admin, requester, unit_manager, admin, driver_management, viewer)
- unit_id (opsiyonel)

### units
- id
- name
- manager_user_id

### requests
- id
- requester_user_id
- unit_id
- status (created, unit_approved, unit_rejected, admin_approved, admin_rejected, assigned, completed)
- requested_at
- needed_at
- notes
- driver_id (opsiyonel)
- vehicle_id (opsiyonel)

### approvals
- id
- request_id
- approver_user_id
- approver_role (unit_manager, admin)
- decision (approved, rejected)
- decided_at

### drivers
- id
- name
- phone
- active

### vehicles
- id
- plate
- model
- capacity
- active

### assignments
- id
- request_id
- driver_id
- vehicle_id
- assigned_by_user_id
- assigned_at

### notifications
- id
- request_id
- recipient_user_id
- channel (email, in_app, sms)
- payload
- sent_at

## Temel İlişkiler
- users.unit_id -> units.id
- units.manager_user_id -> users.id
- requests.requester_user_id -> users.id
- approvals.request_id -> requests.id
- assignments.request_id -> requests.id
- assignments.driver_id -> drivers.id
- assignments.vehicle_id -> vehicles.id
