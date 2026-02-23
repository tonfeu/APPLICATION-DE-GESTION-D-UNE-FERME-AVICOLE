from django.contrib import admin
from .models import Client, Facture, FactureProduct

# Register your models here.

admin.site.register(Client)
admin.site.register(Facture)
admin.site.register(FactureProduct)

