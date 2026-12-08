from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

# Create your models here.

class Status(models.TextChoices):
    PENDING = 'PENDING', 'En attente'  # clef, valeur affichée
    CONFIRMED = 'CONFIRMED', 'Confirmé'
    CANCELED = 'CANCELED', 'Annulé'

class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to= 'prescription/', blank= True, validators= [FileExtensionValidator(allowed_extensions=['pdf'])],)
    duration = models.PositiveIntegerField(default= 30)
    created_at = models.DateTimeField(auto_now_add= True)
    updated_at = models.DateTimeField(auto_now= True)
    status = models.CharField(choices= Status.choices, default= Status.PENDING)

    patient = models.ForeignKey('AccountApp.Patient', on_delete= models.CASCADE, related_name= 'appointments')  #CASCADE : si le patient est supprimé, ses rendez-vous seront supprimés aussi / appointments est le nom de l'attribut qui sera utilisé pour accéder aux rendez-vous d'un patient : clef étrangère vers le modèle Patient

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete= models.CASCADE, related_name= 'appointments')  #CASCADE : si le docteur est supprimé, ses rendez-vous seront supprimés aussi / appointments est le nom de l'attribut qui sera utilisé pour accéder aux rendez-vous d'un docteur : clef étrangère vers le modèle Doctor

    class Meta:
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ['-created_at']  # Tri par date de création décroissante par défaut

    def __str__(self):
        return f"Appointment {self.id} - {self.patient.first_name} {self.patient.last_name} with Dr.{self.doctor.first_name} {self.doctor.last_name} on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')} - Status: {self.status}"