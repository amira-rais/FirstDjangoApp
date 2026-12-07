from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator ,RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

# Create your models here.

#validator reutilisables
phone_validator = RegexValidator(regex= r'^\d{8}$', message="Phone number must be at least 8 digits long.")

CIN_validator = RegexValidator(regex= r'^\d{8}$', message="CIN must be at least 8 digits long.")

def validate_past_date(value):
    if value >= timezone.now().localdate():
        raise ValidationError("Birth date must be in the past.")


class User (AbstractUser):
    pass

class Spesiality(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Spesiality'
        verbose_name_plural = 'Spesialities'
        ordering = ['name']  # Tri par nom par défaut

    def __str__(self):
        return self.name

class Doctor (User):
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    phone_number = models.CharField(max_length=8, unique=True, validators=[phone_validator])
    specialities = models.ManyToManyField(Spesiality, related_name='doctors')

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
        ordering = ['license_number']  # Tri par numéro de licence par défaut

    def __str__(self):
        return f"Dr.{self.first_name} {self.last_name}"

class Patient (User):
    phone = models.CharField(max_length=8, unique=True, validators=[phone_validator])
    national_id = models.CharField(max_length=8, unique=True, validators=[CIN_validator])

    #methode 1 : ecrire une fonction validator (ligne 14)
    # // birth_date = models.DateField(Validators=[validate_past_date])
    #methode 2 : utiliser la validation dans clean()
    birth_date = models.DateField()
    def clean(self):
        if self.birth_date >= timezone.localdate():
            raise ValidationError("Birth date must be in the past.")

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
        ordering = ['username']  # Tri par nom d'utilisateur par défaut

    def __str__(self):
        return f"M/Mme {self.first_name} {self.last_name}"
