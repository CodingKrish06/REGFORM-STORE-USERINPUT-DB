from django import forms
from .models import Registration


class RegistrationForm(forms.ModelForm):
    def clean_full_name(self):
        v = (self.cleaned_data.get("full_name") or "").strip()
        if not v:
            raise forms.ValidationError("Full name is required.")
        return v

    def clean_email(self):
        v = (self.cleaned_data.get("email") or "").strip().lower()
        if not v:
            raise forms.ValidationError("Email is required.")

        if Registration.objects.filter(email__iexact=v).exists():
            raise forms.ValidationError("This email has already been submitted.")
        return v

    def clean_phone(self):
        v = (self.cleaned_data.get("phone") or "").strip()
        # Basic sanity check: digits with optional +, spaces and hyphens.
        # Keeps it simple and avoids rejecting valid international formats.
        import re

        if not re.fullmatch(r"[+]?[-\d\s]{7,25}", v):
            raise forms.ValidationError("Enter a valid phone number.")
        return v

    def clean_address(self):
        v = (self.cleaned_data.get("address") or "").strip()
        if not v:
            raise forms.ValidationError("Address is required.")
        return v

    class Meta:
        model = Registration
        fields = [
            "full_name",
            "email",
            "phone",
            "address",
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "name@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "+1 555 123 4567"}),
            "address": forms.Textarea(attrs={"rows": 3, "placeholder": "Street, city, etc."}),
        }



