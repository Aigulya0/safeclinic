from rest_framework import serializers
from .models import Doctor, Branch, Patient, Service

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = "__all__"

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = "__all__"

class DoctorSerializer(serializers.ModelSerializer):
    branch = BranchSerializer(read_only=True)
    branch_id = serializers.PrimaryKeyRelatedField(source="branch", queryset=Branch.objects.all(), write_only=True, required=False)
    services = ServiceSerializer(many=True, read_only=True)
    services_ids = serializers.PrimaryKeyRelatedField(many=True, source="services", queryset=Service.objects.all(), write_only=True, required=False)

    class Meta:
        model = Doctor
        fields = ["id", "first_name", "last_name", "specialization", "phone", "email", "branch", "branch_id", "services", "services_ids"]

class PatientSerializer(serializers.ModelSerializer):
    primary_branch = BranchSerializer(read_only=True)
    primary_branch_id = serializers.PrimaryKeyRelatedField(source="primary_branch", queryset=Branch.objects.all(), write_only=True, required=False)

    class Meta:
        model = Patient
        fields = ["id", "first_name", "last_name", "birth_date", "phone", "email", "notes", "primary_branch", "primary_branch_id"]
