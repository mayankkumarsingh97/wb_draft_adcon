import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams


from opportunity.models import Opportunity
from . models import *
from home.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"



class LeadForm(forms.Form):
    title = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control' }))
    company_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    email = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'email','class':'form-control'}))
    phone = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    status = forms.ChoiceField(required=False,choices=LEAD_STATUS,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control status','data-style':'select-with-transition','id':'id_status'}))
    source = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    address_line = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    street = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    city = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    state = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    postcode = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    country = forms.ChoiceField(required=False,choices=COUNTRIES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    website = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    description = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control','rows':'5'}))
    assigned_to = forms.ModelMultipleChoiceField(required=False,queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    account_name = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    opportunity_amount = forms.DecimalField(required=False,widget=forms.TextInput(attrs={'type':'number','class':'form-control'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    enquiry_type = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    tags = forms.ModelMultipleChoiceField(required=False,queryset=Tags.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    contacts = forms.ModelMultipleChoiceField(queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    created_from_site = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    teams = forms.ModelMultipleChoiceField(queryset=Teams.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))

    class Meta:
        model = Lead
