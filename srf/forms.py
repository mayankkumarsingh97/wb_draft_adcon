import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams

from observation.models import Observation
from uuc.models import UUCMaster

from opportunity.models import Opportunity
from . models import *
from home.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField

email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"


class srfItemForm(forms.ModelForm):
    job_no = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    instrument = forms.ModelChoiceField(queryset=UUCMaster.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    mfrno = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control mfrno'}))
    range = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control range'}))
    least_count = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control least_count'}))
    make_model = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control make-model'}))
    accuracy = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control accuracy'}))
    partyID = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control partyID'}))
    charges = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control charges'}))
    accessories = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control accessories'}))
    class Meta:
        model = SRFItem
        fields = '__all__'

class SRFForm(forms.ModelForm):

    validity_of_calibration_const = (
       ('3_month', '3 Months'),
       ('6_month', '6 Months'),
       ('1_year', '1 Year'),
       ('2_year', '2 Year'),

    )
    reviewed_By = (
       ('Technical Manager', 'Technical Manager'),
       ('Quality Manager', 'Quality Manager'),
       ('Admin', ' Admin'),


    )

    decision_rule=(
       ('APPLICABLE', 'APPLICABLE'),
       ('NOT APPLICABLE', 'NOT APPLICABLE'),
    )
    ACCOUNT_STATUS_CHOICE = (("open", "Open"), ("close", "Close"))
    srfno = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control srfNo', 'disabled': 'true', 'id':'id_srfno'}))
    status = forms.ChoiceField(required=False,choices=STATUS_CHOICE,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control status','data-style':'select-with-transition'}))
    priorities = forms.ChoiceField(required=False,choices=PRIORITY_CHOICE,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control priorities','data-style':'select-with-transition'}))
    applied_date = forms.DateField(widget=forms.TextInput(attrs={'type':'date','class':'form-control applied_date'}))
    customer_ref = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    cust_date = forms.DateField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    # customer_name = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    customer = forms.ModelChoiceField(queryset=Account.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    adderess = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    # contact_no = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    contact = forms.ModelChoiceField(queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_contact','data-live-search':'true'}))
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control', 'id': 'id_contact_name'}))
    instrument = forms.ModelMultipleChoiceField(required=False,queryset=SRFItem.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    decision_rule = forms.ChoiceField(required=False,choices=decision_rule,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}))

    validity_of_calibration = forms.ChoiceField(required=False,choices=validity_of_calibration_const,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}))
    # special =  forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    reviewed_By = forms.ChoiceField(required=False,choices=reviewed_By,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}))
    special_instructions =  forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control', 'id':'id_special_instructions'}))
    customer_sign = forms.ImageField(required=False,widget=forms.FileInput(attrs={'class':'form-control'}))
    expected_date = forms.DateField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    starting_date = forms.DateField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    end_date = forms.DateField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    billNo = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    bill_date = forms.DateField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    signature = forms.ModelChoiceField(queryset=Signature.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white sign','data-style':'select-with-transition','data-size':'10','id':'id_signature','data-live-search':'true'}))
    preparedBy = forms.ModelChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white preparedBy','data-style':'select-with-transition','data-size':'10','id':'id_preparedBy','data-live-search':'true'}))
    checkedBy = forms.ModelChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_checkedBy','data-live-search':'true'}))
    receivedBy = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    reviewedBy = forms.ModelChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    location = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    class Meta:
        model = ServiceRequirement
        fields = '__all__'
        exclude = ('receivedBy','reviewedBy', 'created_by', 'created_on', )
