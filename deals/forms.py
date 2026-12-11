from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(
        max_length=254, widget=forms.EmailInput(attrs={'autocomplete': 'email'})
    )

    class Meta(UserCreationForm.Meta):
        fields = ('username', 'email')

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if get_user_model().objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email


class GreetingForm(forms.Form):
    email = forms.EmailField(
        label='Recipient’s email address',
        max_length=254,
        widget=forms.EmailInput(attrs={
            'autocomplete': 'email',
            'class': 'form-control-1',
            'placeholder': 'Recipient’s email address',
        }),
        error_messages={
            'required': 'Enter the recipient’s email address.',
            'invalid': 'Enter a valid email address.',
        },
    )
