from . models import *
from django import forms



class ProcedureMasterForm(forms.ModelForm):

    environmental_condition_temp = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    environmental_condition_humidity = forms.CharField(widget=forms.TextInput(attrs={'type': 'text', 'class': 'form-control'}))
    purpose = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    scope = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    section_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    issue_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    ref_standard = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))

    calibrated_by = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    cert_no = forms.CharField(widget=forms.TextInput(attrs={'type':'text','class':'form-control'}))
    calibration_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control calibration_date'}))
    calibration_due_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control calibration_due_date'}))
    checked_in_date = forms.DateField(widget=forms.TextInput(attrs={'type': 'date', 'class': 'form-control checked_in_date'}))


    class Meta:
        model = ProcedureMaster
        fields = '__all__'