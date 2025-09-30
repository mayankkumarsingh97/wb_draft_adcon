from django.contrib import admin
from .models import *
from instrument.models import *
# Register your models here.
# from django_reverse_admin import ReverseModelAdmin
# class UncertaintyItemInline(admin.TabularInline):
#     model = UncertaintyItem
#     def get_form(self, request, obj=None, **kwargs):
#         form = super(UncertaintyItemInline, self).get_form(request, obj, **kwargs)
#         queryNeed = self.master_equipment.procedure_master.master_equipment.all()
#         form.fields['master_equipment'].queryset = queryNeed
#         return form
# #     readonly_fields = ('distribution','parameters', 'degree_of_freedom')
# #     extra = 1
# #     show_change_link = True
#
# @admin.register(Uncertainty)
# class Uncertainty(admin.ModelAdmin):
#     # list_display = ['master_equipment','ub1','ub2','ub3','ub4','ub5','ub6','ub7','ub8','ub9','ub10' ]
#     # search_fields = ('master_equipment','ub1','ub2','ub3','ub4','ub5','ub6','ub7','ub8','ub9','ub10')
#     # # readonly_fields = ('discount_price','slug')
#     # inlines = [UncertaintyItemInline]
#     inline_type = 'stacked'  # or could be 'stacked'
#     list_display = ['master_equipment','ub1','ub2','ub3','ub4','ub5','ub6','ub7','ub8','ub9','ub10' ]
#     # formfield_overrides = {
#     #     models.ManyToManyField: {'widget': CheckboxSelectMultiple},
#     # }
#     # def queryset(self, request):
#     #     qs = super(Uncertainty, self).queryset(request)
#     #     return qs.filter(user=request.user)
#
#
# # admin.site.register(Uncertainty)
# admin.site.register(UncertaintyItem)

admin.site.register(AccessoryMasterSpecification)

class UncertaintyItemInline(admin.TabularInline):
    model = UncertaintyItem
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True


class UncertaintyAccessoryInline(admin.TabularInline):
    model = uncertaintyOfAccessory
    # readonly_fields = ('discount_price','slug')
    extra = 1
    show_change_link = True


admin.site.register(UncertaintyItem)

@admin.register(Uncertainty)
class Uncertainty(admin.ModelAdmin):
    list_display = ['master_equipment','uncertainty_no']
    search_fields = ('master_equipment','uncertainty_no')
    # readonly_fields = ('discount_price','slug')
    inlines = [UncertaintyItemInline, UncertaintyAccessoryInline]
    # formfield_overrides = {
    #     models.ManyToManyField: {'widget': CheckboxSelectMultiple},
    # }


# admin.site.register(etAccessorySpecification)

@admin.register(etAccessorySpecification)
class etAccessoryAdmin(admin.ModelAdmin):
    # model = etAccessorySpecification
    list_display = ['parameters', 'from_range', 'to_range', 'range_unit', 'a_uncertainity', 'a_uncertainity_unit', 'b_uncertainity' , 'b_uncertainity_unit' ]
