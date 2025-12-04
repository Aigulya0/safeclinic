from django.urls import path, include
from rest_framework import routers, viewsets, permissions
from .models import Doctor, Branch, Patient, Service
from .serializers import DoctorSerializer, BranchSerializer, PatientSerializer, ServiceSerializer

# ViewSets
class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# Router
router = routers.DefaultRouter()
router.register(r"doctors", DoctorViewSet)
router.register(r"branches", BranchViewSet)
router.register(r"patients", PatientViewSet)
router.register(r"services", ServiceViewSet)

# Swagger
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Safe Clinic API",
        default_version="v1",
        description="API for Safe Clinic",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("", include(router.urls)),
    path("docs/", schema_view.with_ui("swagger", cache_timeout=0), name="api_docs"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="api_redoc"),
]
