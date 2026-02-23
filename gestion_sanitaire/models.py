from django.db import models
from django.utils import timezone

class CalendrierVaccinTraitement(models.Model):
    TYPE_CHOICES = [
        ('vaccin', 'Vaccin'),
        ('traitement', 'Traitement')
    ]

    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    nom = models.CharField(max_length=100)
    groupe_pou = models.ForeignKey('manageprod.Groupepou', on_delete=models.CASCADE, related_name='calendrier', blank=True, null=True)
    date_debut = models.DateField()
    date_fin = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        groupe = self.groupe_pou.indicatif if self.groupe_pou else "Tous les groupes"
        return f"{self.get_type_display()} prévu pour {groupe} du {self.date_debut} au {self.date_fin or 'indéfini'}"


# Create your models here.
class Veterinaire(models.Model):
    nom = models.CharField(max_length=100)
    contact = models.CharField(max_length=100, blank=True, null=True)
    specialisation = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nom



class VisiteVeterinaire(models.Model):
    veterinaire = models.ForeignKey('Veterinaire', on_delete=models.CASCADE, blank=True, null=True)
    date = models.DateField(default=timezone.now)
    groupepou = models.ForeignKey('manageprod.Groupepou', on_delete=models.CASCADE, related_name='visite')
    observations = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Visite du {self.date} par {self.veterinaire.nom}" if self.veterinaire else f"Visite du {self.date}"



class HistoriqueVaccinTraitement(models.Model):
    TYPE_CHOICES = [
        ('vaccin', 'Vaccin'),
        ('traitement', 'Traitement')
    ]

    type = models.CharField(max_length=10, choices=TYPE_CHOICES, blank=True, null=True)
    nom = models.CharField(max_length=100, blank=True, null=True)
    groupepou = models.ForeignKey('manageprod.Groupepou', on_delete=models.CASCADE, related_name='historique')
    date = models.DateField(default=timezone.now)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.get_type_display()} effectué pour {self.groupepou.indicatif} le {self.date}"
