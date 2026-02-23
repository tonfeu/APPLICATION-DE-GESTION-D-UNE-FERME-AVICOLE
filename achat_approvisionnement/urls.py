from django.urls import path
from achat_approvisionnement import views
from achat_approvisionnement import views as achat_approvisionnement_views



urlpatterns = [
    path('stock-list/', achat_approvisionnement_views.stock_list, name='stock_list'),
    path('add-stock/', achat_approvisionnement_views.add_stock, name='add_stock'),
    path('add-categorie/', achat_approvisionnement_views.add_categorie, name='add_categorie'),
    path('add-unite/', achat_approvisionnement_views.add_unite, name='add_unite'),
    path('', achat_approvisionnement_views.acceuil, name='acceuil'),

]