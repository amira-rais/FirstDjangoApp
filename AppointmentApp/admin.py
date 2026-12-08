from django.contrib import admin
from .models import Appointment
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'status', 'created_at')
    search_fields = ('patient__username', 'doctor__username', 'status')
    ordering = ('-created_at',)
    list_filter = ('status', 'created_at')
    list_per_page = 10
    fieldsets = (
        ("Appointment Details", {"fields": ("reason", "prescription", "duration", "status")}),
        ("Patient Information", {"fields": ("patient",)}),
        ("Doctor Information", {"fields": ("doctor",)}),
    )