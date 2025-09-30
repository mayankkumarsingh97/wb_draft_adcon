from django.contrib import admin
from .models import Quotation

# Register your models here.

from .models import *
admin.site.register(Quotation)
admin.site.register(QuotationItem)
