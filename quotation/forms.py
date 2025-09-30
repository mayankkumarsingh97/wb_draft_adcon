import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams
from observation.models import Observation

from opportunity.models import Opportunity
from . models import *
from home.models import *
from instrument.models import *
from job.models import *
from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"


class QuotationForm(forms.ModelForm):
    ref_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    cal_address = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control cal_address'}))
    discount = forms.IntegerField(widget=forms.TextInput(attrs={'type':'text','class':'form-control', 'id':'id_discount'}))
    conveyance = forms.IntegerField(widget=forms.TextInput(attrs={'type':'text','class':'form-control abc'}))
    # contact_person = forms.ModelMultipleChoiceField(required=False,queryset=Contact.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'id_contact_person','data-live-search':'true','multiple':'multiple'}))
    opportunity = forms.ModelChoiceField(required=False,queryset=Opportunity.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))
    contact = forms.ModelChoiceField(required=False,queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_contact_person','data-live-search':'true'}))
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control','id':'id_contact_name'}))
    account = forms.ModelChoiceField(required=True,queryset=Account.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_account','data-live-search':'true'}))
    calibration_address = forms.ModelChoiceField(required=False,queryset=Address.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_calibration_address','data-live-search':'true','multiple':'multiple'}))
    work_date = forms.DateField(widget=forms.TextInput(attrs={'type':'date','class':'form-control work_date', 'id':'id_work_date'}))
    instrument = forms.ModelMultipleChoiceField(required=False,queryset=instrumentMaster.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    # jobitems = forms.ModelMultipleChoiceField(required=False,queryset=JobItems.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white jobitems','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    comment = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control'}))
    is_approved = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    quotation_status = forms.ChoiceField(choices=Quotation_Status)
    remarks = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control remarks','id':'id_remarks'}))

    class Meta:
        model = Quotation

        exclude = ('created_on', 'created_by','is_approved')
    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     self.fields['calibration_address'].queryset = Address.objects.none()



class QuotationItemForm(forms.Form):
    s_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    itemName = forms.ModelMultipleChoiceField(required=False,queryset=QuotationItem.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-live-search':'true','multiple':'multiple'}))
    qty = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control qtyE'}))
    unit_price = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control upE'}))

    class Meta:
        model = QuotationItem
        fields = ( 'itemName', 'qty', 'unit_price')
