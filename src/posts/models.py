from django.db import models

class Post(models.Model):
    titre = models.CharField(max_length=100)
    auteur = models.CharField(max_length=50)

    def __str__(self):
        return self.titre
# Create your models here.
