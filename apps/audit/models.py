from django.db import models

from apps.accounts.models import User


class AuditLog(models.Model):
    actor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=100)
    entity = models.CharField(max_length=120)
    entity_id = models.CharField(max_length=64)
    before_payload = models.JSONField(null=True, blank=True)
    after_payload = models.JSONField(null=True, blank=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class AuthEvent(models.Model):
    event = models.CharField(max_length=80)
    username = models.CharField(max_length=150)
    success = models.BooleanField(default=False)
    ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
