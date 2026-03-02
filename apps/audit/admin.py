from django.contrib import admin

from .models import AuditLog, AuthEvent

admin.site.register(AuditLog)
admin.site.register(AuthEvent)
