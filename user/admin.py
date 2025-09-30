from django.contrib import admin
from user.models import User, OfficeLocation, Division,Level

# Register your models here.

admin.site.register(User)
admin.site.register(OfficeLocation)
admin.site.register(Division)
admin.site.register(Level)

