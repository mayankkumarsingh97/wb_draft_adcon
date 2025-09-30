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
from job.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"




class EnquiryForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control name'}))
    company_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control company_name'}))
    email = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'email','class':'form-control'}))
    phone = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    address_line = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control address_line', 'id':'id_address_line'}))
    street = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    city = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    state = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    postcode = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    country = forms.ChoiceField(required=False,choices=COUNTRIES,widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'2','id':'id_country','data-live-search':'true'}))
    Lead = forms.ModelChoiceField(queryset=Lead.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    Opportunity = forms.ModelChoiceField(queryset=Opportunity.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    Account = forms.ModelChoiceField(queryset=Account.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    JobItems = forms.ModelMultipleChoiceField(queryset=JobItems.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'id_created_by','data-live-search':'true'}))
    created_on = forms.DateTimeField(widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))
    is_active = forms.BooleanField(required=False,widget=forms.TextInput(attrs={'type':'checkbox'}))

    class Meta:
        model = Enquiry

        exclude = ('created_on','Lead', 'Opportunity','Account','created_on')

class EnquiryItemForm(forms.Form):
    s_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    itemName = forms.ModelMultipleChoiceField(required=False,queryset=QuotationItem.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-live-search':'true','multiple':'multiple'}))
    qty = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control qtyE'}))
    unit_price = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control upE'}))

    class Meta:
        model = EnquiryItem
        fields = ( 'itemName', 'qty', 'unit_price')
