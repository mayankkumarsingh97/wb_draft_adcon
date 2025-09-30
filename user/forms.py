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


class UserForm(forms.ModelForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    first_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control '}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    email = forms.CharField(widget=forms.TextInput(attrs={'type':'email','class':'form-control'}))
    empcode = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    empcode = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    designation = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    short_introduction = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    is_admin = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    is_staff = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    date_joined = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    role = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    has_sales_access = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    has_marketing_access = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))
    location = forms.ModelChoiceField(required=False,queryset=OfficeLocation.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))
    division = forms.ModelChoiceField(required=False,queryset=Division.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_contact_person','data-live-search':'true'}))
    level = forms.ModelChoiceField(required=False,queryset=Level.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_account','data-live-search':'true'}))


    class Meta:
        model = User
        fields = "__all__"
