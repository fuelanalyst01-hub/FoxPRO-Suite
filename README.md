# FoxPRO Suite

Production-ready baseline Django implementation of the FoxPRO Suite specification with:

- RBAC-ready custom user model and assignment tables.
- Fuel entry workflow with validation and variance controls.
- Attendance check-in/check-out using video + GPS fields.
- Audit/auth event, operations health, backup models.
- Versioned REST API starter under `/api/v1/`.
- Bootstrap-based responsive templates and PWA manifest/service worker shell.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Apps

- `apps/accounts`
- `apps/fuel`
- `apps/attendance`
- `apps/reports`
- `apps/audit`
- `apps/ops`
- `apps/api`

## Notes

- Database defaults to SQLite while keeping ORM/models PostgreSQL-compatible.
- UTC is used for storage, and local rendering can be extended for Asia/Karachi formatting.
- This baseline is intentionally structured for extension with DRF serializers, Celery, and richer reporting.
