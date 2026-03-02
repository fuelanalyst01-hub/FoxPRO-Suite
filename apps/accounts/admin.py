from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import EmployeeOfficeAssignment, Office, Site, User, UserSiteAssignment

admin.site.register(User, UserAdmin)
admin.site.register(Office)
admin.site.register(Site)
admin.site.register(UserSiteAssignment)
admin.site.register(EmployeeOfficeAssignment)
