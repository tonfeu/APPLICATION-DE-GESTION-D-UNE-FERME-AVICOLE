from django import forms
from django.forms import ModelForm
from datetime import date
from django.forms.models import ModelChoiceField
from django.utils import timezone
from django.forms import modelformset_factory
from datetime import datetime

from .models import Enclos, Groupepou, Ponte, Eclosion, Mortalite, Croissance, Actquot, Consommation, Produits, Categories, Pretavendre

class EnclosForm(forms.ModelForm):
    class Meta:
        model = Enclos
        fields = ['indicatif', 'description', 'espacequarantaine', 'superficie']


class GroupepouForm(forms.ModelForm):
    enclos = forms.ModelChoiceField(queryset=Enclos.objects.all(), empty_label="Sélectionnez un enclos",
                                    to_field_name="id", widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = Groupepou
        fields = ['indicatif', 'arrivedate', 'description', 'nombremale', 'nombrefemele',
                  'agemoyen', 'poidsmoyen', 'type', 'enclos']
        widgets = {
            'indicatif': forms.TextInput(attrs={'class': 'form-control'}),
            'arrivedate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'nombremale': forms.NumberInput(attrs={'class': 'form-control'}),
            'nombrefemele': forms.NumberInput(attrs={'class': 'form-control'}),
            'agemoyen': forms.NumberInput(attrs={'class': 'form-control'}),  # Champ pour l'âge moyen
            'poidsmoyen': forms.NumberInput(attrs={'class': 'form-control'}),  # Champ pour le poids moyen
            'type': forms.Select(attrs={'class': 'form-control'}),
            'enclos': forms.Select(attrs={'class': 'form-control'}),
        }

    save_and_create_another = forms.BooleanField(required=False, widget=forms.HiddenInput())

class PonteForm(forms.ModelForm):
    class Meta:
        model = Ponte
        fields = ['nombre']
        widgets = {
            'nombre': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class EclosionForm(forms.ModelForm):
    class Meta:
        model = Eclosion
        fields = ['quantite', 'nombremalades', 'nombremorts']
        widgets = {
            'quantite': forms.NumberInput(attrs={'class': 'form-control'}),
            'nombremalades': forms.NumberInput(attrs={'class': 'form-control'}),
            'nombremorts': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class MortaliteForm(forms.ModelForm):
    class Meta:
        model = Mortalite
        fields = ['nombre', 'raison', 'mesures']
        widgets = {
            'nombre': forms.NumberInput(attrs={'class': 'form-control'}),
            'raison': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'mesures': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class CroissanceForm(forms.ModelForm):
    class Meta:
        model = Croissance
        fields = ['poidsmoyen', 'observations']
        widgets = {
            'poidsmoyen': forms.NumberInput(attrs={'class': 'form-control'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ActquotForm(forms.ModelForm):
    class Meta:
        model = Actquot
        fields = ['activitesEffectuees']
        widgets = {
            'activitesEffectuees': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ConsommationForm(forms.ModelForm):
    class Meta:
        model = Consommation
        fields = ['stock', 'unite', 'quantite', 'commentaire']
        widgets = {
            'stock': forms.Select(attrs={'class': 'form-control'}),
            'unite': forms.Select(attrs={'class': 'form-control'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control'}),
            'commentaire': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

ConsommationFormSet = modelformset_factory(
    Consommation,
    form=ConsommationForm,
    extra=1  # Nombre de formulaires supplémentaires initialement affichés
)

class ProduitsForm(forms.ModelForm):
    class Meta:
        model = Produits
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }

class CategoriesForm(forms.ModelForm):
    class Meta:
        model = Categories
        fields = ['produit', 'nom', 'description']
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }

class PretavendreForm(forms.ModelForm):
    class Meta:
        model = Pretavendre
        fields = ['produit', 'categorie', 'quantite', 'conditionnement', 'groupepou']
        labels = {
            'produit': 'Produit/Catégorie',
            'categorie': 'Catégorie',
            'quantite': 'Quantité',
            'conditionnement': 'Conditionnement',
            'groupepou': 'Groupe de provenance',
        }
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'conditionnement': forms.TextInput(attrs={'class': 'form-control'}),
            'groupepou': forms.Select(attrs={'class': 'form-control'}),
        }



