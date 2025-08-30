from django.contrib.auth.forms import UserCreationForm, AunthenticationForm
from django.contrib.auth.models import User
from django import forms
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "passowrd1", "password2"]


