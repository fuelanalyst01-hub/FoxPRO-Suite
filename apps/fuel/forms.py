from django import forms

from .models import FuelEntry


class FuelEntryForm(forms.ModelForm):
    class Meta:
        model = FuelEntry
        fields = [
            "site",
            "entry_date",
            "shift",
            "opening_qty",
            "received_qty",
            "consumed_qty",
            "closing_qty",
            "variance_reason",
            "status",
        ]
