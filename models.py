from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255, db_index=True)
    land_proof = models.FileField(upload_to='proofs/')
    contact = models.CharField(max_length=15, validators=[
        RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Invalid phone number.")])
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Farmer'
        verbose_name_plural = 'Farmers'

    def __str__(self):
        return self.name
