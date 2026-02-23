from django.db import models
from django.db.models import Count
from django.utils import timezone
from achat_approvisionnement.models import ProduitStock, UniteDeMesure
# Create your models here.


class Enclos(models.Model):
    indicatif = models.CharField(max_length=50)
    description = models.TextField()
    espacequarantaine = models.BooleanField()
    superficie = models.FloatField()

    def __str__(self):
        return self.indicatif

    @staticmethod
    def count_unoccupied():
        return Enclos.objects.annotate(num_groups=Count('groupepou')).filter(num_groups=0).count()

class Groupepou(models.Model):
    POULE_TYPES = (
        ('indigene', 'Poules indigènes ou locales'),
        ('chair', 'Poules de chair'),
        ('pondeuse', 'Poules pondeuses'),
        ('ornement', 'Poules d\'ornement'),
        ('ferme', 'Poules de ferme')
    )

    indicatif = models.CharField(max_length=50, null=True, blank=True)
    arrivedate = models.DateField()
    description = models.TextField()
    nombremale = models.IntegerField()
    nombrefemele = models.IntegerField()
    agemoyen = models.IntegerField()
    poidsmoyen = models.FloatField()
    type = models.CharField(max_length=50, choices=POULE_TYPES, verbose_name='Type de Poule', null=True, blank=True)
    enclos = models.ForeignKey('Enclos', on_delete=models.CASCADE, default=1, related_name='groupepou')

    def __str__(self):
        return self.indicatif

    def get_total_individus(self):
        return self.nombremale + self.nombrefemele


    def get_poids_moyen_display(self):
        poids_moyen = self.poidsmoyen
        if poids_moyen >= 1000:
            return f"{poids_moyen // 1000} kg"
        else:
            return f"{poids_moyen} g"

    def get_age_moyen_display(self):
        age_moyen = self.agemoyen
        months = age_moyen // 4
        weeks = (age_moyen % 4) // 1
        days = (age_moyen % 4) % 1 * 7
        if weeks == 0 and days == 0:
            return f"{months} mois"
        elif weeks == 0:
            return f"{months} mois, {int(days)} jour(s)"
        elif days == 0:
            return f"{months} mois, {weeks} semaine(s)"
        else:
            return f"{months} mois, {weeks} semaine(s), {int(days)} jour(s)"


class Ponte(models.Model):
    date = models.DateField(default=timezone.now)
    nombre = models.IntegerField(null=True, blank=True)
    groupepou = models.ForeignKey(Groupepou, on_delete=models.CASCADE, related_name='pontes')

class Eclosion(models.Model):
    date = models.DateField(default=timezone.now)
    quantite = models.IntegerField(null=True, blank=True)
    nombremalades = models.IntegerField(null=True, blank=True)
    nombremorts = models.IntegerField(null=True, blank=True)
    groupepou = models.ForeignKey(Groupepou, on_delete=models.CASCADE, related_name='eclosions')

class Mortalite(models.Model):
    date = models.DateField(default=timezone.now)
    nombre = models.IntegerField(null=True, blank=True)
    raison = models.TextField(null=True, blank=True)
    mesures = models.TextField(null=True, blank=True)
    groupepou = models.ForeignKey(Groupepou, on_delete=models.CASCADE, related_name='mortalites')

class Croissance(models.Model):
    date = models.DateField(default=timezone.now)
    poidsmoyen = models.FloatField(null=True, blank=True)
    observations = models.TextField(null=True, blank=True)
    groupepou = models.ForeignKey(Groupepou, on_delete=models.CASCADE, related_name='croissances')

class Actquot(models.Model):
    date = models.DateField(default=timezone.now)
    activitesEffectuees = models.TextField(null=True, blank=True)
    groupepou = models.ForeignKey(Groupepou, on_delete=models.CASCADE, related_name='Actquot')

class Consommation(models.Model):
    date = models.DateField()
    stock = models.ForeignKey('achat_approvisionnement.ProduitStock', on_delete=models.CASCADE, blank=True, null=True)
    quantite = models.PositiveIntegerField()
    unite = models.ForeignKey(UniteDeMesure, on_delete=models.CASCADE)
    commentaire = models.TextField(blank=True, null=True)
    groupepou = models.ForeignKey('Groupepou', null=True, blank=True, on_delete=models.CASCADE, related_name='Consommation')

    def __str__(self):
        return f"{self.stock.nom} - {self.quantite} {self.unite.abbreviation}"
class Produits(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.nom

class Categories(models.Model):
    nom = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    produit = models.ForeignKey('Produits', on_delete=models.CASCADE, related_name='categories')
    def __str__(self):
        return f"{self.produit.nom} - {self.nom}"

class Pretavendre(models.Model):
    quantite = models.IntegerField()
    date = models.DateField(default=timezone.now)
    produit = models.ForeignKey('Produits', related_name='Pretavendre', on_delete=models.CASCADE, null=True, blank=True)
    categorie = models.ForeignKey('Categories', on_delete=models.CASCADE, null=True, blank=True, related_name='Pretavendre')
    conditionnement = models.CharField(max_length=50, null=True, blank=True)
    groupepou = models.ForeignKey('Groupepou', on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name='pretavendre')
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_name()} ({self.conditionnement})" if self.conditionnement else self.get_name()

    def get_name(self):
        return self.produit.nom if self.produit else self.categorie.nom