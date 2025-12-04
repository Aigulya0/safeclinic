from django.contrib import admin
from .models import Branch, Service, Doctor, Patient

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "phone")
    search_fields = ("name", "address", "phone")

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "price")
    search_fields = ("name",)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "specialization", "branch")
    list_filter = ("branch", "specialization")
    search_fields = ("first_name", "last_name", "specialization")

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "phone", "primary_branch")
    search_fields = ("first_name", "last_name", "phone", "email")
