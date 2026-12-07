from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Spesiality

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    #Formulaire de création d'utilisateur personnalisé :
    #username, password haché
    #+identité
    add_fieldsets = UserAdmin.add_fieldsets +  (
        ("Informations personnelles", {
            "classes": ("wide",),
            "fields": ("first_name", "last_name", "email"),
        }),
    )

@admin.register(Spesiality)
class SpesialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email')
    search_fields = ('email',)
    ordering = ('username',)
    list_per_page = 5
    list_filter = ('username', 'email',)
    fieldsets = (
        ("Account", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email', 'license_number')
    search_fields = ('license_number',)
    ordering = ('license_number',)
    list_filter = ('specialities', 'username',)
    list_per_page = 5
    fieldsets = (
        ("Account", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Doctor", {"fields": ("license_number", "specialities")}),
    )