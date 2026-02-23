from django import forms
from django.forms import ModelForm
from datetime import date
from django.forms.models import ModelChoiceField
from django.utils import timezone
from django.forms import modelformset_factory
from datetime import datetime
from .models import Client

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'adresse_ville', 'adresse_quartier', 'contact_whatsapp', 'type_client']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse_ville': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse_quartier': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_whatsapp': forms.TextInput(attrs={'class': 'form-control'}),
            'type_client': forms.Select(attrs={'class': 'form-control'}),
        }


