from django.contrib import admin

# Register your models here.
from .models import *

class etAccessoriesMasterInline(admin.TabularInline):
    model = etAccessoriesMasterItem
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True



class CertItemInline(admin.TabularInline):
    model = CertItem
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True



class dialGuageTesterInline(admin.TabularInline):
    model = dialGuageTester
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True

class WeigingBalanceInline(admin.TabularInline):
    model = WeigingBalanceCertificate
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True

class WeightInline(admin.TabularInline):
    model = WeightCertificate
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True

class PressureInline(admin.TabularInline):
    model = PressureCertificate
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['instrument_cert']

    inlines = [CertItemInline, dialGuageTesterInline, WeigingBalanceInline, WeightInline, PressureInline]


@admin.register(CertItem)
class CertItemAdmin(admin.ModelAdmin):
    list_display = ['parameter', 'instrumentCertificate', 'value_std', 'value_std_unit', 'value_uuc', 'value_uuc_unit', 'uncertain', 'instrumentCertificate']



@admin.register(dialGuageTester)
class dialGuageTesterAdmin(admin.ModelAdmin):
    list_display = ['instrumentCertificate', 'nominal_reading', 'nominal_unit', 'forward_error', 'forward_error_unit', 'backward_error', 'backward_error_unit']

@admin.register(AccessoriesMasterCertificate)
class AccessoriesCertificateAdmin(admin.ModelAdmin):
    list_display = ['instrument_cert']
    inlines = [etAccessoriesMasterInline]