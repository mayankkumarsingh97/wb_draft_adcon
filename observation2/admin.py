from django.contrib import admin

# Register your models here.
from .models import *


admin.site.register(Observation)

admin.site.register(etobservation)

admin.site.register(etItem)
admin.site.register(dimobservation)
admin.site.register(dimItem)


admin.site.register(Pressure)
admin.site.register(pressureItem)


admin.site.register(WeighingBalance)
admin.site.register(WeighingBalanceItem)

admin.site.register(weightobservation)
admin.site.register(MassItem)