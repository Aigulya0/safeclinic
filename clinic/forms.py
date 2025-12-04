from django import forms
from .models import Doctor, Branch, Patient, Service

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ["first_name", "last_name", "specialization", "phone", "email", "branch", "services"]
        widgets = {"services": forms.CheckboxSelectMultiple()}

class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ["name", "address", "phone"]

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["first_name", "last_name", "birth_date", "phone", "email", "primary_branch", "notes"]

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ["name", "description", "price"]
