from django import forms
from .models import Farmer, MilkEntry

class FarmerForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['name', 'serial_number']

class MilkEntryForm(forms.ModelForm):
    class Meta:
        model = MilkEntry
        fields = ['farmer', 'date', 'shift', 'liters', 'fat', 'rate']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
