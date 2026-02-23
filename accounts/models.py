from django.db import models
from django.contrib.auth.models import User

class Farm(models.Model):
    name = models.CharField(max_length=100)
    ville = models.CharField(max_length=255)
    quartier = models.CharField(max_length=255)
    contact_de_la_ferme = models.CharField(max_length=255)
    owner = models.OneToOneField(User, on_delete=models.CASCADE)  # Utilisez User directement

    def __str__(self):
        return self.name

class Role(models.Model):
    responsable_ventes = models.BooleanField(default=False)
    responsable_approvisionnement = models.BooleanField(default=False)
    responsable_production = models.BooleanField(default=False)
    directeur = models.BooleanField(default=False)

    def __str__(self):
        roles = []
        if self.responsable_ventes:
            roles.append("Responsable des ventes")
        if self.responsable_approvisionnement:
            roles.append("Responsable de l'approvisionnement")
        if self.responsable_production:
            roles.append("Responsable de la production")
        if self.directeur:
            roles.append("Directeur")
        return ', '.join(roles)

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Utilisez User directement
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    role = models.ManyToManyField(Role)

    def __str__(self):
        return f"{self.user.username} - {self.role} - {self.farm.name}"
