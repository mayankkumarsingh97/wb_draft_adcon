from django.contrib import admin
from .models import *

# Register your models here.


class InstrumentalSpecificationInline(admin.TabularInline):
    model = InstrumentalSpecification
    extra = 1
    show_change_link= True




@admin.register(UUCMaster)
class instrumentMasterT(admin.ModelAdmin):
    list_display=['instrument_name', 'material_type']
    search_fields=['instrument_name', 'material_type']
    inlines=[InstrumentalSpecificationInline]

admin.site.register(InstrumentType)
