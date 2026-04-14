from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):

    class Meta:
        model = User
        fields = ["username", "password1", "password2"]


    def clean_password1(self):

        password = self.cleaned_data.get("password1")

        if len(password) < 5:
            raise forms.ValidationError(
                "Password must be at least 5 characters"
            )

        return password