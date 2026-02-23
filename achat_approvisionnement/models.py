from django.db import models

class Fournisseur(models.Model):
    nom = models.CharField(max_length=100)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.nom

class UniteDeMesure(models.Model):
    nom = models.CharField(max_length=50)
    abbreviation = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.nom} ({self.abbreviation})"

class CategorieProduitStock(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class ProduitStock(models.Model):
    nom = models.CharField(max_length=100)
    categorie = models.ForeignKey(CategorieProduitStock, on_delete=models.CASCADE)
    unite = models.ForeignKey(UniteDeMesure, on_delete=models.CASCADE)
    stock_minimum = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nom

class CommandeAchat(models.Model):
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.CASCADE)
    date_commande = models.DateField(auto_now_add=True)
    date_reception = models.DateField(blank=True, null=True)
    etat = models.CharField(max_length=50, choices=[('En cours', 'En cours'), ('Reçue', 'Reçue')], default='En cours')

    def __str__(self):
        return f"Commande {self.id} - {self.fournisseur.nom}"

class LigneCommande(models.Model):
    commande = models.ForeignKey(CommandeAchat, related_name='lignes', on_delete=models.CASCADE)
    produit = models.ForeignKey(ProduitStock, on_delete=models.CASCADE, blank=True, null=True)
    quantite = models.DecimalField(max_digits=10, decimal_places=2)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.produit.nom} - {self.quantite} {self.produit.unite}"

class Stock(models.Model):
    produit = models.ForeignKey(ProduitStock, on_delete=models.CASCADE, blank=True, null=True)
    quantite = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.produit.nom} - {self.quantite} {self.produit.unite}"

class HistoriqueApprovisionnement(models.Model):
    produit = models.ForeignKey(ProduitStock, on_delete=models.CASCADE, blank=True, null=True)
    quantite = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    source = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.produit.nom} - {self.quantite} {self.produit.unite} le {self.date}"
