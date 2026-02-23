"""
URL configuration for pfe project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('manageprod/', include('manageprod.urls')),
    path('achat_approvisionnement/', include('achat_approvisionnement.urls')),
    path('gestion_sanitaire/', include('gestion_sanitaire.urls')),
    path('gestion_ventes/', include('gestion_ventes.urls')),
    path('espace_directeur/', include('espace_directeur.urls')),
]