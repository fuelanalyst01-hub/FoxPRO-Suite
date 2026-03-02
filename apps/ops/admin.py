from django.contrib import admin

from .models import BackupJob, RestoreJob, SystemHealthSnapshot

admin.site.register(SystemHealthSnapshot)
admin.site.register(BackupJob)
admin.site.register(RestoreJob)
