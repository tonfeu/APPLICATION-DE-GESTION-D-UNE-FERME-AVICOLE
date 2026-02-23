from django.urls import path
from accounts import views as accounts_views
from django.contrib.auth.views import LogoutView
# app_name = 'accounts'
from .views import create_responsable

urlpatterns = [
    path('signup/director/', accounts_views.director_signup, name='director_signup'),
    path('workspace/director/', accounts_views.director_workspace, name='director_workspace'),

    path('', accounts_views.login_view, name='login'),
    # Autres URLs pour les différents espaces de travail
    path('sales-manager/', accounts_views.sales_manager_workspace, name='sales_manager_workspace'),
    path('supply-manager/', accounts_views.supply_manager_workspace, name='supply_manager_workspace'),
    path('production-manager/', accounts_views.production_manager_workspace, name='production_manager_workspace'),
    path('director/', accounts_views.director_workspace, name='director_workspace'),
    path('create_responsable/', create_responsable, name='create_responsable'),
    # path('default/', accounts_views.default_workspace, name='default_workspace'),

]
