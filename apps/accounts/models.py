from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class SoftDeleteQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_deleted=False)


class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    objects = SoftDeleteQuerySet.as_manager()

    class Meta:
        abstract = True

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])


class Office(SoftDeleteModel):
    name = models.CharField(max_length=120, unique=True)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class Site(SoftDeleteModel):
    office = models.ForeignKey(Office, on_delete=models.PROTECT, related_name="sites")
    name = models.CharField(max_length=120)
    code = models.CharField(max_length=20, unique=True)
    geofence_lat = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    geofence_lng = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    geofence_radius_m = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = ("office", "name")

    def __str__(self):
        return f"{self.office.code}-{self.name}"


class User(AbstractUser, SoftDeleteModel):
    ROLE_ADMIN = "admin"
    ROLE_SUPERVISOR = "supervisor"
    ROLE_EMPLOYEE = "employee"
    ROLE_CHOICES = [
        (ROLE_ADMIN, "Administrator"),
        (ROLE_SUPERVISOR, "Supervisor"),
        (ROLE_EMPLOYEE, "Employee"),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_EMPLOYEE)
    force_password_change = models.BooleanField(default=True)
    phone_number = models.CharField(max_length=20, blank=True)

    @property
    def is_admin(self) -> bool:
        return self.role == self.ROLE_ADMIN


class UserSiteAssignment(models.Model):
    supervisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="site_assignments")
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name="supervisors")
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("supervisor", "site", "effective_from")


class EmployeeOfficeAssignment(models.Model):
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name="office_assignments")
    office = models.ForeignKey(Office, on_delete=models.PROTECT)
    site = models.ForeignKey(Site, on_delete=models.PROTECT, null=True, blank=True)
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("employee", "office", "site", "effective_from")
