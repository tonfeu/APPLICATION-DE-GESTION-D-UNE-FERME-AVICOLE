from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from accounts.models import Profile
# Create your views here.
# def acceuil(request):
#     if not request.user.is_authenticated or not Profile.objects.filter(user=request.user, role__directeur=True).exists():
#         return redirect('login')  # Rediriger vers la page de connexion si ce n'est pas le cas
#     return render(request, 'espace_directeur/acceuil.html')
def acceuil(request):
    return render(request, 'espace_directeur/acceuil.html')