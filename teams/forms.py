
import csv
import re
from common.utils import *
from common.models import User,Address
from accounts.models import Tags,Account
from contacts.models import Contact
from teams.models import Teams
from master.models import Observation

from opportunity.models import Opportunity
from . models import *
from home.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
email_regex = "^[_a-zA-Z0-9-]+(\.[_a-zA-Z0-9-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*(\.[a-zA-Z]{2,4})$"




class TeamsForm(ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    parent = forms.ModelChoiceField(required=False,queryset=Teams.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true'}))
    teamlead = forms.ModelChoiceField(required=False,queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true'}))
    description = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control'}))
    user = forms.ModelMultipleChoiceField(queryset=User.objects.all(),widget = forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','id':'select-source','data-live-search':'true','multiple':'multiple'}))
    created_by = forms.ModelChoiceField(required=False,queryset=User.objects.all(),widget=forms.Select(attrs={'type':'select','class':'selectpicker form-control bg-white','data-style':'select-with-transition','data-size':'10','id':'select-source','data-live-search':'true'}))
    created_on = forms.DateTimeField(required=False,widget=forms.TextInput(attrs={'type':'date','class':'form-control'}))

    class Meta:
        model = Teams
        exclude = ['created_by', 'created_on']

    def __init__(self, *args, **kwargs):
        super(TeamsForm, self).__init__(*args, **kwargs)
        self.fields['user'].label = "Members"
