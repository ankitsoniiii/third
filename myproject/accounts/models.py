from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django import forms

class RegisterForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)   
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        