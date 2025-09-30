import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams
from observation.models import Observation
from quotation.models import Quotation

from opportunity.models import Opportunity
from . models import *
from home.models import *
from common.utils import *
from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"


class woItemForm(forms.ModelForm):
    UUC_item =forms.ModelChoiceField(queryset=UUCMaster.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control wo_uuc bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))
    qty = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control qtyE'}))
    unit_price = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control upE'}))

    class Meta:
        model = woItem
        fields = ( 'UUC_item', 'qty', 'unit_price')




class workingorderForm(forms.ModelForm):
    wo_item =forms.ModelMultipleChoiceField(queryset=woItem.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true','multiple':'multiple'}))
    # company_name = forms.ModelChoiceField(queryset=Account.objects.all())
    status = forms.ChoiceField(choices=STATUS_CHOICE)
    # status.widget = forms.ChoiceField(widget=forms.RadioSelect)
    contact_name = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control', 'id': 'id_contact_name'}))
    priority = forms.ChoiceField(choices=PRIORITY_CHOICE)
    contact = forms.ModelChoiceField(queryset=Contact.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))
    account = forms.ModelChoiceField(queryset=Account.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))
    # quotation_approved = forms.BooleanField()
    # assigned_to = forms.ModelMultipleChoiceField(queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    assigned_on = forms.ChoiceField(required=False, choices=SITE_CHOICE,  widget=forms.Select( attrs={'type': 'select', 'class': 'selectpicker form-control', 'data-style': 'select-with-transition', 'id':'id_assigned_on'}))
    #assigned_to = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white ','data-style':'select-with-transition','data-size':'10','data-live-search':'true', 'id':'id_assigned_to', }))
    assigned_to = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true','id':'id_assigned_to',}))
    # assigned_to = forms.ModelChoiceField(queryset=User.objects.all(),widget=forms.CheckboxSelectMultiple({'data-style':'select-with-transition','data-size':'10','data-live-search':'true', 'id':'id_assigned_to',}))
    quotation = forms.ModelChoiceField(queryset=Quotation.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}))

    # assigned_to = forms.ModelMultipleChoiceField(required=False, queryset=User.objects.all(), widget=forms.Select(
    #     attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
    #            'id': 'id_assigned_to', 'data-live-search': 'true', 'multiple': 'multiple'}))

    class Meta:
        model = workingorder
        fields = ( 'working_status', 'priorities', 'contact', 'account', 'quotation', 'assigned_to', 'wo_item','contact_name', 'assigned_on')
        widgets = {


        # 'company_name': forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}),
        'working_status' : forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}),
        'priorities' : forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition'}),
        'account' : forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}),
        'contact' : forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}),
        # 'quotation_approved' : forms.BooleanField(widget=forms.TextInput(attrs={'type':'checkbox'})),
        'assigned_to' : forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'}),
        'quotation' : forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','data-live-search':'true'})
        # 'instrument' :forms.Select(attrs={'type':'select','class':'selectpicker form-control','data-style':'select-with-transition','multiple':'multiple'})

        # work_file = forms.FileField(required=False,widget=forms.FileInput(attrs={'class':'form-control'}))

        }
    #
    # def __init__(self, *args, **kwargs):
    #     instance = kwargs.get('instance', None)
    #
    #     super(workingorderForm, self).__init__(*args, **kwargs)
    #
    #     if instance:
    #         self.initial['company_name'] = instance.company_name
    #         self.initial['status'] = instance.working_status
    #         self.initial['priority'] = instance.priorities
    #         self.initial['contact'] = instance.contact
    #         self.initial['account'] = instance.account
    #         self.initial['assigned_to'] = instance.assigned_to
    #         self.initial['quotation'] = instance.quotation
    #         self.initial['instrument'] = instance.instrument
    #         self.initial['workfile'] = instance.workfile
