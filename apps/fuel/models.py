from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from apps.accounts.models import Site, SoftDeleteModel, User


class FuelEntry(SoftDeleteModel):
    STATUS_DRAFT = "draft"
    STATUS_SUBMITTED = "submitted"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"

    SHIFT_CHOICES = [("day", "Day"), ("night", "Night")]
    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_SUBMITTED, "Submitted"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
    ]

    site = models.ForeignKey(Site, on_delete=models.PROTECT, related_name="fuel_entries")
    entry_date = models.DateField()
    shift = models.CharField(max_length=20, choices=SHIFT_CHOICES)
    opening_qty = models.DecimalField(max_digits=12, decimal_places=2)
    received_qty = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    consumed_qty = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    closing_qty = models.DecimalField(max_digits=12, decimal_places=2)
    closing_expected = models.DecimalField(max_digits=12, decimal_places=2, editable=False, default=0)
    variance_qty = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    variance_reason = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name="fuel_created")
    approved_by = models.ForeignKey(User, on_delete=models.PROTECT, null=True, blank=True, related_name="fuel_approved")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["site", "entry_date", "shift"],
                condition=models.Q(is_deleted=False),
                name="uniq_active_fuel_entry_site_date_shift",
            )
        ]

    def clean(self):
        for field in ["opening_qty", "received_qty", "consumed_qty", "closing_qty"]:
            if getattr(self, field) < 0:
                raise ValidationError({field: "Negative quantities are not allowed."})

        expected = self.opening_qty + self.received_qty - self.consumed_qty
        variance = self.closing_qty - expected
        threshold = Decimal(str(settings.APP_DEFAULTS["fuel_variance_threshold"]))
        if abs(variance) > threshold and not self.variance_reason:
            raise ValidationError({"variance_reason": "Variance reason is required for threshold violations."})

    def save(self, *args, **kwargs):
        self.closing_expected = self.opening_qty + self.received_qty - self.consumed_qty
        self.variance_qty = self.closing_qty - self.closing_expected
        self.full_clean()
        super().save(*args, **kwargs)
