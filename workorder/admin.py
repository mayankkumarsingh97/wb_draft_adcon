from django.contrib import admin
from .models import workingorder, woItem
# Register your models here.

admin.site.register(workingorder)
admin.site.register(woItem)