from django import forms

from .models import Catagory


class CatagoryForm(forms.ModelForm):
    class Meta:
        model = Catagory
        fields = ['name']
        labels = {'name': 'Catagory'}
        widgets = {
            'name': forms.TextInput(attrs={'name': 'catname', 'required': True}),
        }