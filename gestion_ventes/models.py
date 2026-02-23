from django.db import models
from django.utils import timezone
from manageprod.models import Categories, Groupepou, Pretavendre
# Create your models here.

class Client(models.Model):
    TYPE_CHOICES = (
        ('particulier', 'Particulier'),
        ('entreprise', 'Entreprise'),
    )

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    adresse_ville = models.CharField(max_length=100)
    adresse_quartier = models.CharField(max_length=100)
    contact_whatsapp = models.CharField(max_length=20)
    type_client = models.CharField(max_length=20, choices=TYPE_CHOICES)

    def __str__(self):
        return f"{self.nom} {self.prenom}"



class Facture(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    facture_date_time = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    credit = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Facture"
        verbose_name_plural = "Factures"

    def __str__(self):
        return f"Facture #{self.pk} - {self.client}"

    @property
    def get_total(self):
        produits = self.factureproduct_set.all()
        total = sum(produit.total_a for produit in produits)
        return total

class FactureProduct(models.Model):
    facture = models.ForeignKey(Facture, on_delete=models.CASCADE)
    produit = models.ForeignKey(Pretavendre, on_delete=models.CASCADE)
    quantity_achat = models.IntegerField()
    price_finich = models.DecimalField(max_digits=10, decimal_places=2)
    total_a = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.produit} - {self.quantity_achat}"
