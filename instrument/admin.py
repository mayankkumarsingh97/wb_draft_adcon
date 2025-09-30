from django.contrib import admin
from .models import *
# Register your models here.


admin.site.register(instrumentMaster)
admin.site.register(equipmentLogbook)
admin.site.register(maintenanceRecord)
admin.site.register(calibrationRecord)
admin.site.register(InternalAuditPlan)
admin.site.register(InternalAuditSignatureAndName)
admin.site.register(InternalAuditNonConformity)
admin.site.register(InternalAuditObservationRecord)
admin.site.register(AuditSummaryReport)
admin.site.register(MaterialMaster)


#
#
#
# class InstrumentalSpecificationInline(admin.TabularInline):
#     model = etMasterDetail
#     extra = 1
#     show_change_link= True




@admin.register(etMasterDetail)
class instrumentMasterT(admin.ModelAdmin):
    list_display=['instrument', 'category', 'type','info', 'unit','accuracy', 'uncertainty', 'unit' ]


@admin.register(AccessoriesMaster)
class AccessoriesMasterT(admin.ModelAdmin):
    list_display=['instrument_name', 'parameter', 'units','size', 'lc_resolution', 'make', 'serial_no', 'id_mark', 'calibrated_by', 'cert_no','calibration_date', 'calibration_due_date'  ]
    # search_fields=['instrument_name', 'material_type'], ''
    # inlines=[InstrumentalSpecificationInline]



@admin.register(etAccessoryDetail)
class instrumentMasterT(admin.ModelAdmin):
    list_display=['instrument', 'category', 'type','info', 'unit','accuracy', 'uncertainty', 'unit' ]


# @admin.register(calibrationInstrCertificate)
# class InstrCertificateAdmin(admin.ModelAdmin):
#     list_display = ['instrument_name', 'parameter', 'range', 'range_unit', 'frequency', 'frequency_unit']
#
#
# @admin.register(instrumentsCertItem)
# class instrumentsCertItemAdmin(admin.ModelAdmin):
#     list_display = ['instrumentCertificate', 'value_std', 'value_std_unit', 'value_uuc', 'value_uuc_unit', 'uncertain', 'instrumentCertificate']