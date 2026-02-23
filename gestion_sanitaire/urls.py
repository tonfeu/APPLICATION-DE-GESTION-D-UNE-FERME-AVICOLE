from django.urls import path
from gestion_sanitaire import views
from gestion_sanitaire import views as gestion_sanitaire_views



urlpatterns = [
    # path('stock-list/', gestion_sanitaire_views.stock_list, name='stock_list'),
    path('liste_veto/', gestion_sanitaire_views.liste_veto, name='liste_veto'),
    path('supprimer_veto/', gestion_sanitaire_views.supprimer_veto, name='supprimer_veto'),
    path('modifier_veto/', gestion_sanitaire_views.modifier_veto, name='modifier_veto'),
    path('creer_veto/', gestion_sanitaire_views.creer_veto, name='creer_veto'),

    path('calendrier/', gestion_sanitaire_views.calendrier, name='calendrier'),
    path('get-events/', gestion_sanitaire_views.get_events, name='get_events'),
    path('add-event/', gestion_sanitaire_views.add_event, name='add_event'),
    path('update-event/', gestion_sanitaire_views.update_event, name='update_event'),
    path('delete-event/', gestion_sanitaire_views.delete_event, name='delete_event'),
]