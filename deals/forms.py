from django import forms
from .models import Wish

class WishForm(forms.ModelForm):
    class Meta:
        model = Wish
        fields = ['author', 'wish']
        labels = {
            'author': 'Name',
            'wish': 'Your Wish',
        }
        widgets = {
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'wish': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }