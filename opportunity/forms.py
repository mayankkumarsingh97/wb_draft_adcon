import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams


from opportunity.models import Opportunity
from . models import *
from opportunity.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"



class OpportunityForm(forms.ModelForm):
    company_name = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    email = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'email','class':'form-control'}))
    phone = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    status = forms.ChoiceField(required=False,choices=LEAD_STATUS,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control ','data-style':'select-with-transition'}))
    address_line = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    source = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    street = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    city = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    state = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    postcode = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    country = forms.ChoiceField(required=False,choices=COUNTRIES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))

    account = forms.ModelChoiceField(required=False,queryset=Account.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))

    stage = forms.ChoiceField(choices=STAGES,widget=forms.TextInput(attrs={'type':'select','class':'form-control'}))
    currency = forms.ChoiceField(required=False,choices=CURRENCY_CODES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    amount = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control amount', 'id':'id_amount'}))
    lead_source = forms.ChoiceField(required=False,choices=SOURCES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))

    probability = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control','id':'id_contact_name'}))
    contacts = forms.ModelMultipleChoiceField(queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    closed_by = forms.ModelChoiceField(required=False,queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    closed_on = forms.DateTimeField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    # closed_on = forms.DateField(widget=forms.TextInput(attrs={'type':'date','class':'form-control closed_on'}))
    description = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control','rows':'5'}))
    assigned_to = forms.ModelMultipleChoiceField(queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control','id':'id_closed_on'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    tags = forms.ModelMultipleChoiceField(required=False,queryset=Tags.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    teams = forms.ModelMultipleChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))

    class Meta:
        model = Opportunity
        fields="__all__"
