from django import forms
from manageprod.models import Groupepou
from .models import Veterinaire, CalendrierVaccinTraitement, HistoriqueVaccinTraitement, VisiteVeterinaire



class HistoriqueVaccinTraitementForm(forms.ModelForm):
    class Meta:
        model = HistoriqueVaccinTraitement
        fields = ['type', 'nom', 'description']
        widgets = {
            'type': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }

class VisiteVeterinaireForm(forms.ModelForm):
    veterinaire = forms.ModelChoiceField(
        queryset=Veterinaire.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Sélectionnez le vétérinaire",
        required=False
    )

    class Meta:
        model = VisiteVeterinaire
        fields = ['veterinaire', 'observations']
        widgets = {
            'observations': forms.Textarea(attrs={'class': 'form-control'}),
        }


class VeterinaireForm(forms.ModelForm):
    class Meta:
        model = Veterinaire
        fields = ['nom', 'contact', 'specialisation']
#
# class CalendrierVaccinTraitementForm(forms.ModelForm):
#     class Meta:
#         model = CalendrierVaccinTraitement
#         fields = ['type', 'nom', 'groupe_pou', 'date_debut', 'date_fin', 'description']

class CalendrierForm(forms.ModelForm):
    TOUS_LES_GROUPES = 'tous'  # Valeur spéciale pour "Tous les groupes"

    groupe_pou = forms.ChoiceField(
        choices=[(TOUS_LES_GROUPES, 'Tous les groupes')] + [(g.id, g.indicatif) for g in Groupepou.objects.all()]
    )

    class Meta:
        model = CalendrierVaccinTraitement
        fields = ['type', 'nom', 'groupe_pou', 'date_debut', 'date_fin', 'description']
        labels = {
            'type': 'Type',
            'nom': 'Nom',
            'groupe_pou': 'Bande',
            'date_debut': 'Date de debut',
            'date_fin': 'Date de fin',
            'description': 'Description du vaccin ou du traitement',
        }
        widgets = {
            'date_debut': forms.DateInput(attrs={'type': 'date'}),
            'date_fin': forms.DateInput(attrs={'type': 'date'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        groupe_pou = self.cleaned_data.get('groupe_pou')
        if groupe_pou == self.TOUS_LES_GROUPES:
            instance.groupe_pou = None
        else:
            instance.groupe_pou_id = groupe_pou
        if commit:
            instance.save()
        return instance
