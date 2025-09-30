import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams

from .forms import *
from opportunity.models import Opportunity
from . models import *
from accounts.models import *
from . models import *
from leads.models import *

from django import forms
# from django.forms import AddressForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"


class AccountForm(forms.ModelForm):
    ACCOUNT_STATUS_CHOICE = (("open", "Open"), ("close", "Close"))
    company_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    email = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    phone = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    industry = forms.ChoiceField(required=False,choices=INDCHOICES,widget=forms.TextInput(attrs={'type':'select','class':'form-control'}))
    billing_address_line = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control billing_address_line','id':"id_billing_address_line"}))
    billing_street = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    billing_city = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    billing_state = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    billing_postcode = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    billing_country = forms.ChoiceField(required=False,choices=COUNTRIES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    company_logo = forms.ImageField()
    department = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    website = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    description = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control','rows':'5'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    tags = forms.ModelMultipleChoiceField(required=False,queryset=Tags.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    status = forms.ChoiceField(choices=LEAD_STATUS,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}))
    lead = forms.ModelChoiceField(queryset=Lead.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    contacts = forms.ModelMultipleChoiceField(queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    assigned_to = forms.ModelMultipleChoiceField(queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    teams = forms.ModelMultipleChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    calibration_address=forms.ModelMultipleChoiceField(queryset=Address.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    class Meta:
        model = Account
        fields = '__all__'

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['calibration_address'].queryset = Address.objects.none()
