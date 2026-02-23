from django import forms
from .models import ProduitStock, UniteDeMesure, CategorieProduitStock, Fournisseur

class ProduitStockForm(forms.ModelForm):
    class Meta:
        model = ProduitStock
        fields = ['nom', 'categorie', 'unite', 'stock_minimum']

class UniteDeMesureForm(forms.ModelForm):
    class Meta:
        model = UniteDeMesure
        fields = ['nom', 'abbreviation']

class CategorieStockForm(forms.ModelForm):
    class Meta:
        model = CategorieProduitStock
        fields = ['nom']

class FournisseurForm(forms.ModelForm):
    class Meta:
        model = Fournisseur
        fields = ['nom', 'adresse', 'telephone', 'email']