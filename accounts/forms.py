# forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Farm, Role, Profile

class DirectorSignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2','email']

class FarmForm(forms.ModelForm):
    class Meta:
        model = Farm
        fields = ['name', 'ville', 'quartier', 'contact_de_la_ferme']

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

class ProfileForm(forms.ModelForm):
    responsable_ventes = forms.BooleanField(required=False, label="Responsable des ventes")
    responsable_approvisionnement = forms.BooleanField(required=False, label="Responsable de l'approvisionnement")
    responsable_production = forms.BooleanField(required=False, label="Responsable de la production")
    directeur = forms.BooleanField(required=False, label="Directeur")

    class Meta:
        model = Profile
        fields = []

    def save(self, commit=True):
        profile = super().save(commit=False)
        role, created = Role.objects.get_or_create(
            responsable_ventes=self.cleaned_data['responsable_ventes'],
            responsable_approvisionnement=self.cleaned_data['responsable_approvisionnement'],
            responsable_production=self.cleaned_data['responsable_production'],
            directeur=self.cleaned_data['directeur']
        )
        profile.role.clear()
        profile.role.add(role)
        if commit:
            profile.save()
        return profile



class ResponsableForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, initial='defaultpassword123')
    role = forms.ModelMultipleChoiceField(queryset=Role.objects.all(), widget=forms.CheckboxSelectMultiple)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def __init__(self, *args, **kwargs):
        self.farm = kwargs.pop('farm', None)
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            profile = user.profile
            profile.farm = self.farm
            profile.save()
            for role in self.cleaned_data['role']:
                profile.role.add(role)
        return user

