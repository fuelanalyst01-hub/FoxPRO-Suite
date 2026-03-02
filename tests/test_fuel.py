from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.accounts.models import Office, Site
from apps.fuel.models import FuelEntry


class FuelValidationTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="sup", password="pass123456A")
        self.office = Office.objects.create(name="Karachi Office", code="KHI")
        self.site = Site.objects.create(office=self.office, name="Station A", code="STA")

    def test_variance_requires_reason(self):
        entry = FuelEntry(
            site=self.site,
            entry_date=date.today(),
            shift="day",
            opening_qty=Decimal("100"),
            received_qty=Decimal("0"),
            consumed_qty=Decimal("10"),
            closing_qty=Decimal("120"),
            created_by=self.user,
        )
        with self.assertRaises(ValidationError):
            entry.full_clean()
