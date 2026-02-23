from django.urls import path
from gestion_ventes import views
from gestion_ventes import views as gestion_ventes_views



urlpatterns = [
    path('acceuil/', gestion_ventes_views.acceuil, name='acceuil'),
    path('pretavendre/', gestion_ventes_views.pretavendre_list, name='pretavendre_list'),

    path('factures/', gestion_ventes_views.facture_list, name='facture_list'),
    path('', gestion_ventes_views.create_facture, name='create_facture'),
    path('historique_facture/', gestion_ventes_views.invoice_history, name='invoice_history'),
    path('supprimer_facture/<int:facture_id>/', gestion_ventes_views.supprimer_facture, name='supprimer_facture'),
    path('credits-contractes/', gestion_ventes_views.credits_contractes, name='credits_contractes'),
    path('changer-etat-credit/<int:pk>/', gestion_ventes_views.changer_etat_credit, name='changer_etat_credit'),
    path('supprimer-facture/<int:pk>/', gestion_ventes_views.supprimer_facture, name='supprimer_facture'),
    path('imprimer_facture/<int:facture_id>/', gestion_ventes_views.imprimer_facture, name='imprimer_facture'),
    path('create-client/', gestion_ventes_views.create_client, name='create_client'),
    path('clients/', gestion_ventes_views.list_clients, name='list_clients'),
    path('get_client_details/', gestion_ventes_views.get_client_details, name='get_client_details'),
    path('edit_client/', gestion_ventes_views.edit_client, name='edit_client'),
    path('delete_clients/', gestion_ventes_views.delete_clients, name='delete_clients'),
]
