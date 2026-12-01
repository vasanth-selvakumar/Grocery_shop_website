from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomerSignUpForm(UserCreationForm):
    mobile_number = forms.CharField(max_length=15, required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'mobile_number', 'password1', 'password2')