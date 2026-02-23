
from django.contrib.auth.models import User

from django.shortcuts import render, redirect
from django.db import transaction
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import user_passes_test
from .forms import DirectorSignUpForm, FarmForm, ResponsableForm
from .models import Profile, Role, Farm
from django.contrib import messages
from .forms import DirectorSignUpForm, UserForm, ProfileForm
from django.contrib.auth.decorators import login_required


def is_director(user):
    return user.profile.role.directeur


@login_required
def create_responsable(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        profile_form = ProfileForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            # Créer l'utilisateur
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            # Créer le profil
            profile = profile_form.save(commit=False)
            profile.user = user  # Associe l'utilisateur au profil
            profile.farm = request.user.profile.farm  # Associe la ferme du directeur

            # Set les rôles dans le profil
            roles = Role.objects.get()
            if profile_form.cleaned_data['responsable_ventes']:
                roles.responsable_ventes = True
            if profile_form.cleaned_data['responsable_approvisionnement']:
                roles.responsable_approvisionnement = True
            if profile_form.cleaned_data['responsable_production']:
                roles.responsable_production = True
            if profile_form.cleaned_data['directeur']:
                roles.directeur = True

            roles.save()  # Enregistre les modifications des rôles

            profile.save()  # Sauvegarde le profil avec les rôles associés

            profile.role.clear()
            profile.role.add(roles)

            return redirect('create_responsable')  # Redirigez vers une URL de succès appropriée
    else:
        user_form = UserForm()
        profile_form = ProfileForm()

    return render(request, 'accounts/create_responsable.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
def director_signup(request):
    if request.method == 'POST':
        user_form = DirectorSignUpForm(request.POST)
        farm_form = FarmForm(request.POST)
        if user_form.is_valid() and farm_form.is_valid():
            user = user_form.save()
            farm = farm_form.save(commit=False)
            farm.owner = user
            farm.save()
            # Assigner le rôle de directeur
            role, created = Role.objects.get_or_create(directeur=True)
            # Profile.objects.create(user=user, farm=farm, role=role)
            profile = Profile.objects.create(user=user, farm=farm)
            profile.role.set([role])
            login(request, user)
            return redirect('director_workspace')
    else:
        user_form = DirectorSignUpForm()
        farm_form = FarmForm()
    return render(request, 'accounts/director_signup.html', {'user_form': user_form, 'farm_form': farm_form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect_user_based_on_role(user)
        else:
            # Vous pouvez ajouter un message d'erreur ici
            pass
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def redirect_user_based_on_role(user):
    profile = Profile.objects.get(user=user)
    if profile.role.filter(directeur=True).exists():
        return redirect('director_workspace')
    elif profile.role.filter(responsable_ventes=True).exists():
        return redirect('sales_manager_workspace')
    elif profile.role.filter(responsable_approvisionnement=True).exists():
        return redirect('supply_manager_workspace')
    elif profile.role.filter(responsable_production=True).exists():
        return redirect('production_manager_workspace')
    else:
        return redirect('login')  # Ou une autre page par défaut si l'utilisateur n'a aucun rôle



def director_workspace(request):
    # Vérifier si l'utilisateur est connecté et a le rôle de directeur
    if not request.user.is_authenticated or not Profile.objects.filter(user=request.user, role__directeur=True).exists():
        return redirect('login')  # Rediriger vers la page de connexion si ce n'est pas le cas
    return render(request, 'espace_directeur/acceuil.html')


def sales_manager_workspace(request):
    if not request.user.is_authenticated or not Profile.objects.filter(user=request.user, role__directeur=True).exists():
        return redirect('login')  # Rediriger vers la page de connexion si ce n'est pas le cas
    return render(request, 'gestion_ventes/acceuil.html')


def supply_manager_workspace(request):
    if not request.user.is_authenticated or not Profile.objects.filter(user=request.user, role__directeur=True).exists():
        return redirect('login')  # Rediriger vers la page de connexion si ce n'est pas le cas
    return render(request, 'achat_approvisionnement/acceuil.html')


def production_manager_workspace(request):
    if not request.user.is_authenticated or not Profile.objects.filter(user=request.user,
                                                                       role__directeur=True).exists():
        return redirect('login')  # Rediriger vers la page de connexion si ce n'est pas le cas
    return render(request, 'manageprod/acceuil.html')