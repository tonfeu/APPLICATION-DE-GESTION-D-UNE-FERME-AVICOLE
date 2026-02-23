from django.urls import path
from espace_directeur import views as espace_directeur_views



urlpatterns = [
    path('', espace_directeur_views.acceuil, name='acceuil'),
    # path('pretavendre/', gestion_ventes_views.pretavendre_list, name='pretavendre_list'),
    ]
