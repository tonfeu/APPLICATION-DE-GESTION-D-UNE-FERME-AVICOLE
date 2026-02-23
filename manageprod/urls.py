from django.urls import path
from manageprod import views
from manageprod import views as manageprod_views


# app_name = 'manageprod'


urlpatterns = [
    # path('acceuil/', manageprod_views.tableau_bord, name='tableau_bord'),
    path('liste_enclos/', manageprod_views.liste_enclos, name='liste_enclos'),
    path('supprimer_enclos/', manageprod_views.supprimer_enclos, name='supprimer_enclos'),
    path('modifier_enclos/', manageprod_views.modifier_enclos, name='modifier_enclos'),
    path('creer_enclos/', manageprod_views.creer_enclos, name='creer_enclos'),


    # path('delete-enclos/', manageprod_views.delete_enclos, name='delete_enclos'),
    # path('update-enclos/<int:pk>/', manageprod_views.update_enclos, name='update_enclos'),

    path('liste_groupepou/', manageprod_views.liste_groupepou, name='liste_groupepou'),

    # path('create_groupepou/', manageprod_views.create_groupepou, name='create_groupepou'),
    path('groupepou/create/',  manageprod_views.groupepou_create, name='groupepou_create'),
    path('', manageprod_views.journalisation, name='journalisation'),

    path('categorie_produit_list/', manageprod_views.categorie_produit_list, name='categorie_produit_list'),
    path('delete_product/<int:product_id>/', manageprod_views.delete_product, name='delete_product'),
    path('delete_subcategory/<int:subcategory_id>/', manageprod_views.delete_subcategory, name='delete_subcategory'),
    path('edit_product/<int:product_id>/', manageprod_views.edit_product, name='edit_product'),
    path('edit_subcategory/<int:subcategory_id>/', manageprod_views.edit_subcategory, name='edit_subcategory'),

    path('pretavendre/', manageprod_views.pretavendre_list, name='Ppretavendre_list'),
    path('pretavendre/new/', manageprod_views.pretavendre_create, name='pretavendre_create'),
    path('pretavendre/<int:pk>/edit/', manageprod_views.pretavendre_updateAll, name='pretavendre_updateAll'),
    path('pretavendre/<int:pk>/update/', manageprod_views.pretavendre_update, name='pretavendre_update'),
    path('delete_selected/', manageprod_views.delete_selected_pretavendre, name='pretavendre_delete_selected'),


    path('join_acquisition/', manageprod_views.join_acquisition, name='join_acquisition'),
    path('get_unite/', manageprod_views.get_unite, name='get_unite'),
    path('journal/list/', manageprod_views.journal_detail, name='journal-list'),
    path('journal/detail/', manageprod_views.journal_detail, name='journal-detail'),

    path('historiqueVeto/', manageprod_views.journal_detail, name='historiqueVeto'),
    path('historiqueIntervention/', manageprod_views.journal_detail, name='historiqueIntervention'),

]