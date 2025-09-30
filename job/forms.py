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

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"



class JobItemsForm(forms.Form):
    SITE_CHOICE = (
    ('On Site', 'On Site'),
    ('Lab', 'Lab')
    )
    instrumentName = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    instrumentSpec = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    manufacturer = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    serialNo = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    modelNo = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    siteType = forms.ChoiceField(required=False,choices=SITE_CHOICE,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    Location = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    Specification = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    is_converted = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    cycle = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))

    class Meta:
        model = JobItems
