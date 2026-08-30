from django import forms

from .models import Trainee


class TraineeForm(forms.ModelForm):
    class Meta:
        model = Trainee
        fields = ['title', 'publish_date', 'publisher', 'author', 'catagory']
        widgets = {
            'publish_date': forms.DateInput(attrs={'type': 'date'}),
        }