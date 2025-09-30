from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from django.forms import ModelForm, ModelChoiceField
from django.forms import ImageField
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from common.utils import choice_clarification


from .models import UUCMaster
from procedure.models import ProcedureMaster


class UUCForm(forms.ModelForm):
    instrument_name = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    size = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    parameter = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    lc_resolution = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    Price = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    # material_type = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    material_type = forms.ChoiceField(required=False, choices=choice_clarification,
                                                widget=forms.Select(
                                                    attrs={'type': 'select', 'class': 'selectpicker form-control',
                                                           'data-style': 'select-with-transition','data-live-search': 'true'}))
    image = forms.ImageField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    procedure_master = forms.ModelChoiceField(required=False, queryset=ProcedureMaster.objects.all(), widget=forms.Select(
        attrs={'type': 'select', 'class': 'selectpicker form-control bg-white', 'data-style': 'select-with-transition',
               'data-size': '10', 'data-live-search': 'true'}))

    class Meta:
        model = UUCMaster
        fields = ('instrument_name', 'size', 'parameter', 'lc_resolution','material_type', 'image', 'procedure_master', 'Price')
