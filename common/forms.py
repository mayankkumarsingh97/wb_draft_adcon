

import csv
import re
from common.utils import *
# from common.models import User,Address
# from accounts.models import Tags,Account
# from contacts.models import Contact
# from teams.models import Teams

from .forms import *
# from opportunity.models import Opportunity
from . models import *
# from accounts.models import *
from . models import *
# from leads.models import *

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField


class AddressForm(forms.ModelForm):

    shipping_address = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    shipping_street = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    shipping_city = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    shipping_state = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    shipping_postcode = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    shipping_country = forms.CharField(required=False,widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    class Meta:
        model = Address
        fields = '__all__'
