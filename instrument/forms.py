import csv
import re
from common.utils import *
from common.models import User,Address
import calendar
import datetime
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams
# from master.models import Observation
from observation.models import Observation

from opportunity.models import Opportunity
from . models import *
from home.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField

email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"




class InstrumentalDetailForm(forms.Form):
    job_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    instrument = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    make_model = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    mfrno = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    partyID = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    ranged = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    resolution = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    accuracy = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    qty = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    charges = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    total = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    assessaries = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))


    class Meta:
        model = InstrumentalDetail
        # self.fields['user'].label = "Members"


class instrumentMasterForm(forms.ModelForm):
    choice_type = (
        ('Standard Instrument', 'Standard Instrument'),
        ('Master Instrument', 'Master Instrument'))

    choice_clarification = (
        ('RPM', 'RPM'),
        ('Dimension', 'Dimension'),
        ('Thermal', 'Thermal'),
        ('Time_Energy', 'Time_Energy'),
        ('Pressure', 'Pressure'),
        ('Electro_Technical', 'Electro_Technical'),
        ('Volumetric', 'Volumetric'),
        ('Weight', 'Weight'),
        ('Weighing_Balance', 'Weighing_Balance'),

    )

    type = forms.ChoiceField(required=False, choices=choice_type,widget=forms.Select( attrs={'type': 'select', 'class': 'selectpicker form-control','data-style': 'select-with-transition','data-live-search': 'true'}))
    units = forms.ChoiceField(required=False, choices=choice_clarification,widget=forms.Select( attrs={'type': 'select', 'class': 'selectpicker form-control','data-style': 'select-with-transition','data-live-search': 'true'}))
    clarification = forms.ChoiceField(required=False, choices=choice_clarification,widget=forms.Select( attrs={'type': 'select', 'class': 'selectpicker form-control','data-style': 'select-with-transition','data-live-search': 'true'}))

    instrument_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    size = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    make = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    lc_resolution = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    serial_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    id_mark = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    calibrated_by = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    cert_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    calibration_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control calibration_date'}))
    calibration_due_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control calibration_due_date'}))
    checked_in_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control checked_in_date'}))

    # material_type = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    class Meta:
        model = instrumentMaster
        # fields = ('instrument_name', 'size', 'parameter', 'lc_resolution','material_type', 'image', 'procedure_master')
        fields = '__all__'


class maintenanceRecordForm(forms.ModelForm):
    details_of_work_done = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control details_of_work_done'}))
    date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date'}))
    valid_upto = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control valid_upto'}))
    sign = forms.ImageField(required=False, widget=forms.FileInput(attrs={'class':'form-control sign'}))

    class Meta:
        model = maintenanceRecord
        fields = '__all__'


class calibrationRecordForm(forms.ModelForm):
    Acceptance_Criteria = (
        ('Yes', 'Yes'),
        ('No', 'No'),

    )
    calibration_certificate_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control calibration_certificate_no'}))
    date_of_calibration = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_calibration'}))
    calibration_valid_upto = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control calibration_valid_upto'}))
    calibrated_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white calibrated_by', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    acceptance_criteria_matched = forms.ChoiceField(required=False, choices=Acceptance_Criteria, widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control acceptance_criteria_matched', 'data-style': 'select-with-transition',
               'data-live-search': 'true'}))
    date_in_place_at_service = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_in_place_at_service'}))
    approved_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white approved_by', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = calibrationRecord
        fields = '__all__'





class equipmentLogbookForm(forms.ModelForm):
    Operational_Manual = (
        ('Available', 'Available'),
        ('Not Available', 'Not Available'),

    )
    equipment_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    mfrs_sr_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    make = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    condition = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    date_of_purchase = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_purchase'}))
    date_of_placement_in_service = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_placement_in_service'}))
    operational_manual = forms.ChoiceField(required=False, choices=Operational_Manual, widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control', 'data-style': 'select-with-transition',
               'data-live-search': 'true'}))
    identification_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    size = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    location = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    name_of_service_agency = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    contact_person = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    contact_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    acceptance_criteria = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': '5'}))
    calibration_record = forms.ModelChoiceField(required=False, queryset=calibrationRecord.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))

    maintenance_record = forms.ModelChoiceField(required=False, queryset=maintenanceRecord.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    instrument_name = forms.ModelChoiceField(required=False, queryset=instrumentMaster.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))


    class Meta:
        model = equipmentLogbook
        # fields = ('instrument_name', 'size', 'parameter', 'lc_resolution','material_type', 'image', 'procedure_master')
        fields = '__all__'

def year_choices():
    return [(r, r) for r in range(1984, datetime.date.today().year+1)]

MONTH_CHOICES = [(str(i), calendar.month_name[i]) for i in range(1, 13)]
YEAR_CHOICES = [(r, r) for r in range(1984, datetime.date.today().year+1)]


class internalAuditPlanForm(forms.ModelForm):
    audit_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control audit_no'})) 
    year = forms.ChoiceField(required=False, choices=YEAR_CHOICES, widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control year', 'data-style': 'select-with-transition',
               'data-live-search': 'true'}))
    quality_manager = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white quality_manager',
               'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    prepared_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white prepared_by',
               'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    audit_item = forms.ModelChoiceField(required=False, queryset=InternalAuditPlanItem.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = InternalAuditPlan
        fields = '__all__'


class internalAuditPlanItemsForm(forms.ModelForm):
    plan_date_of_audit = forms.DateField(
        widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control plan_date_of_audit'}))
    actual_date_of_audit = forms.DateField(
        widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control actual_date_of_audit'}))
    month = forms.ChoiceField(required=False, choices=MONTH_CHOICES, widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control month', 'data-style': 'select-with-transition',
               'data-live-search': 'true'}))

    class Meta:
        model = InternalAuditPlanItem
        fields = '__all__'


class InternalAuditSignatureAndNameForm(forms.ModelForm):
    # auditeesign = forms.ImageField(widget=forms.TextInput(attrs={'type': 'file', 'class': 'form-control auditeesign'}))
    auditeesign = forms.ImageField(required=False,label="Auditee Signature")
    # auditeesign = forms.FileField(widget=forms.FileInput(attrs={'type':"file",'class': 'rounded_list'}))
    auditeesigndate = forms.DateField(label="Auditee Sign Date", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control auditeesigndate'}))
    date_of_completion = forms.DateField(label="Date Of Completion", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_completion'}))
    auditee = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditeesign', 'data-style': 'select-with-transition','data-size': '10', 'data-live-search': 'true'}))
    auditorsign = forms.ImageField(required=False,label="Auditor Signature")
    auditorsigndate = forms.DateField(label="Auditor Sign Date", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control auditorsigndate'}))
    auditor = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditorsign',
               'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = InternalAuditSignatureAndName
        fields = '__all__'


class InternalAuditNonConformityForm(forms.ModelForm):
    date_of_audit = forms.DateField(label="Date Of Audit", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_audit'}))
    audit_no = forms.ModelChoiceField(queryset=InternalAuditPlan.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white audit_no', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    department = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control department'}))
    area = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control area'}))
    auditor = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditor',
               'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))
    auditee = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditee','data-style': 'select-with-transition','data-size': '10', 'data-live-search': 'true'}))
    nonconformence_clause_no = forms.CharField(label="Clause No:",widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control nonconformence_clause_no'}))
    nonconformity_observed = forms.ModelChoiceField(queryset=InternalAuditSignatureAndName.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white nonconformity_observed','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    agreedcorrective_action = forms.ModelChoiceField(queryset=InternalAuditSignatureAndName.objects.all(),widget=forms.Select(attrs={'type': 'select','class': 'selectpicker form-control bg-white agreedcorrective_action','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    actualcorrectiveaction_taken = forms.ModelChoiceField(queryset=InternalAuditSignatureAndName.objects.all(),widget=forms.Select(attrs={'type': 'select','class': 'selectpicker form-control bg-white actualcorrectiveaction_taken','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    verificationofaction_taken = forms.ModelChoiceField(queryset=InternalAuditSignatureAndName.objects.all(),widget=forms.Select(attrs={'type': 'select','class': 'selectpicker form-control bg-white verificationofaction_taken','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    prepared_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type': 'select','class': 'selectpicker form-control bg-white prepared_by','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = InternalAuditNonConformity
        fields = '__all__'


class InternalAuditObservationRecordItemsForm(forms.ModelForm):
    srno = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control srno'}))
    onservation = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control onservation'}))
    remarks = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control remarks'}))

    class Meta:
        model = InternalAuditObservationRecordItems
        fields = '__all__'


class InternalAuditObservationRecordForm(forms.ModelForm):
    audit_no = forms.ModelChoiceField(queryset=InternalAuditPlan.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white audit_no', 'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    area_of_audit = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control area_of_audit'}))
    auditor_name = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditor_name','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    auditee = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditee','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    date_of_audit = forms.DateField(label="Date Of Audit", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_audit'}))
    internal_auditobs_items = forms.ModelChoiceField(queryset=InternalAuditObservationRecordItems.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white internal_auditobs_items','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    name_and_sign = forms.ModelChoiceField(queryset=InternalAuditSignatureAndName.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white name_and_sign','data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    prepared_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white prepared_by',
               'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = InternalAuditObservationRecord
        fields = '__all__'


class AuditSummaryItemForm(forms.ModelForm):
    nc_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control nc_no'}))
    clause_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control clause_no'}))
    nonconformence_details = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control nonconformence_details'}))
    action_decided = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control action_decided'}))
    actualdateof_completion = forms.DateField(label="Date Of Audit", widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control actualdateof_completion'}))
    remarks = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control remarks'}))

    class Meta:
        model = AuditSummaryItem
        fields = '__all__'


class AuditSummaryReportForm(forms.ModelForm):
    audit_no = forms.ModelChoiceField(queryset=InternalAuditNonConformity.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white audit_no', 'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    auditsummary_items = forms.ModelChoiceField(queryset=AuditSummaryItem.objects.all(), widget=forms.Select(attrs={'type': 'select', 'class': 'selectpicker form-control bg-white auditsummary_items', 'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    prepared_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white prepared_by',
               'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))
    quality_manager = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white quality_manager',
               'data-style': 'select-with-transition', 'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = AuditSummaryReport
        fields = '__all__'





#
# class equipmentLogbookForm(forms.ModelForm):
#     Operational_Manual = (
#         ('Available', 'Available'),
#         ('Not Available', 'Not Available'),
#
#     )
#     equipment_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
#     mfrs_sr_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
#     make = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
#     condition = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
#     date_of_purchase = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_purchase'}))
#     date_of_placement_in_service = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control date_of_placement_in_service'}))
#     operational_manual = forms.ChoiceField(required=False, choices=Operational_Manual, widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control', 'data-style': 'select-with-transition',
#                'data-live-search': 'true'}))
#     identification_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     size = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     location = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     name_of_service_agency = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     contact_person = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     contact_no = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
#     acceptance_criteria = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': '5'}))
#     calibration_record = forms.ModelChoiceField(required=False, queryset=calibrationRecord.objects.all(), widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
#                'data-size': '10', 'data-live-search': 'true'}))
#
#     maintenance_record = forms.ModelChoiceField(required=False, queryset=maintenanceRecord.objects.all(), widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
#                'data-size': '10', 'data-live-search': 'true'}))
#     instrument_name = forms.ModelChoiceField(required=False, queryset=instrumentMaster.objects.all(), widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
#                'data-size': '10', 'data-live-search': 'true'}))
#
#
#     class Meta:
#         model = equipmentLogbook
#         # fields = ('instrument_name', 'size', 'parameter', 'lc_resolution','material_type', 'image', 'procedure_master')
#         fields = '__all__'
#
# def year_choices():
#     return [(r, r) for r in range(1984, datetime.date.today().year+1)]
#
# MONTH_CHOICES = [(str(i), calendar.month_name[i]) for i in range(1, 13)]
# YEAR_CHOICES = [(r, r) for r in range(1984, datetime.date.today().year+1)]
#
# class internalAuditPlanForm(forms.ModelForm):
#     audit_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control audit_no'}))
#     plan_date_of_audit = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control plan_date_of_audit'}))
#     actual_date_of_audit = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control actual_date_of_audit'}))
#     month = forms.ChoiceField(required=False, choices=MONTH_CHOICES, widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control month','data-style': 'select-with-transition',
#                'data-live-search': 'true'}))
#     year = forms.ChoiceField(required=False, choices=YEAR_CHOICES, widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control year', 'data-style': 'select-with-transition',
#                'data-live-search': 'true'}))
#     quality_manager = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(
#         attrs={'type': 'select', 'class': 'selectpicker form-control bg-white quality_manager',
#                'data-style': 'select-with-transition',
#                'data-size': '10', 'data-live-search': 'true'}))
#
#     class Meta:
#         model = InternalAuditPlan
#         fields = '__all__'



class addInstrumentForm(forms.ModelForm):
    instrument_name = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    size = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    units =forms.ChoiceField(required=False,choices=choice_clarification,widget=forms.Select(attrs={'type':'select','class':'selectpicker assshu form-control status','data-style':'select-with-transition','id':'id_status'}))
    instrument_name = forms.CharField(required=False,
                                      widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))




    # size = forms.CharField(max_length=200, verbose_name="Range/Size", null=True)
    # lc_resolution = forms.CharField(max_length=200, verbose_name="L.C/Resolution", null=True)
    # make = forms.CharField(max_length=200, verbose_name="Make & Model", null=True)
    # serial_no = forms.CharField(max_length=200, verbose_name="Serial No.", null=True)
    # id_mark = forms.CharField(max_length=200, verbose_name="ID Mark", null=True)
    # calibrated_by = forms.CharField(max_length=200, verbose_name="Calibrated By", null=True, default="None")
    # coefficient_i = forms.ForeignKey("instrument.MaterialMaster", on_delete=models.SET_NULL, verbose_name="Material",
    #                                   related_name="material_master", blank=True, null=True)
    # cert_no = forms.CharField(max_length=200, verbose_name="cert_no", blank=True, null=True)
    # calibration_date = forms.DateField(default=timezone.now, blank=True, verbose_name="Date of Calibration")
    # calibration_due_date = forms.DateField(default=timezone.now, blank=True, verbose_name="Due Date of Calibration")
    # uncertainty = forms.CharField(max_length=200, verbose_name="Specified Uncertainty", blank=True, null=True)
    # uncertainty_unit = forms.CharField(max_length=200, blank=True, choices=uncertain_unit, default="µm", null=True)
    # accuracy = forms.CharField(max_length=200, verbose_name="Specified Accuracy", blank=True, null=True)
    #
    # drift_of_the_master = forms.CharField(max_length=200, verbose_name="Drift of the Master", blank=True, null=True)
    # correction_coefficient_vt = forms.CharField(max_length=200, verbose_name="Biogancy Correction Coefficient Vt",
    #                                              blank=True, null=True)
    # correction_coefficient_vr = forms.CharField(max_length=200, verbose_name="Biogancy Correction Coefficient Vr",
    #                                              blank=True, null=True)
    # eccentricity = forms.CharField(max_length=200, verbose_name="eccentricity", blank=True, null=True)
    # drift_of_master = forms.CharField(max_length=200, verbose_name="Drift of Master", blank=True, null=True)
    #
    # checked_in_date = forms.DateField(default=datetime.date.today(), blank=True)

    class Meta:
        model = instrumentMaster
        fields = '__all__'