from django.contrib import admin
from .models import UniteDeMesure, CategorieProduitStock, ProduitStock, Fournisseur, CommandeAchat, LigneCommande, HistoriqueApprovisionnement

# Register your models here.

admin.site.register(UniteDeMesure)
admin.site.register(CategorieProduitStock)
admin.site.register(ProduitStock)
admin.site.register(Fournisseur)
admin.site.register(CommandeAchat)
admin.site.register(LigneCommande)
admin.site.register(HistoriqueApprovisionnement)
