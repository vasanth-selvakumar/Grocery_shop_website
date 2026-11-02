import re
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomerSignUpForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=60,
        required=True,
        label="Full name",
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
    )
    mobile_number = forms.CharField(
        max_length=10,
        required=True,
        label="Mobile number",
        widget=forms.TextInput(attrs={"maxlength": "10", "placeholder": "10 digit mobile number"}),
    )
    email = forms.EmailField(
        required=False,
        label="Email (optional)",
        widget=forms.EmailInput(attrs={"placeholder": "name@example.com"}),
    )

    field_order = ["full_name", "mobile_number", "email", "password1", "password2"]

    class Meta:
        model = CustomUser
        fields = ("email", "mobile_number")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Django default neelama irukura help text-a chinnadhaakkurom
        self.fields["password1"].help_text = "Minimum 8 characters"
        self.fields["password2"].help_text = ""

    def clean_mobile_number(self):
        mobile = self.cleaned_data["mobile_number"].strip()
        if not re.fullmatch(r"[6-9]\d{9}", mobile):
            raise forms.ValidationError("Enter a valid 10 digit mobile number (starts with 6-9).")
        if CustomUser.objects.filter(mobile_number=mobile).exists() or \
           CustomUser.objects.filter(username=mobile).exists():
            raise forms.ValidationError("This mobile number is already registered.")
        return mobile

    def save(self, commit=True):
        user = super().save(commit=False)

        # Full name -> first_name + last_name
        parts = self.cleaned_data["full_name"].strip().split(" ", 1)
        user.first_name = parts[0]
        user.last_name = parts[1] if len(parts) > 1 else ""

        # Mobile number thaan username
        user.mobile_number = self.cleaned_data["mobile_number"]
        user.username = self.cleaned_data["mobile_number"]

        if commit:
            user.save()
        return user