from django.urls import path
from . import views

app_name = "clinic"

urlpatterns = [
    path("login/", views.ClinicLoginView.as_view(), name="login"),
    path("logout/", views.ClinicLogoutView.as_view(), name="logout"),
    path("home/", views.HomeView.as_view(), name="home"),

    # doctors
    path("doctors/", views.DoctorListView.as_view(), name="doctors_list"),
    path("doctors/add/", views.DoctorCreateView.as_view(), name="doctor_add"),
    path("doctors/<int:pk>/", views.DoctorDetailView.as_view(), name="doctor_detail"),
    path("doctors/<int:pk>/edit/", views.DoctorUpdateView.as_view(), name="doctor_edit"),

    # branches
    path("branches/", views.BranchListView.as_view(), name="branches_list"),
    path("branches/add/", views.BranchCreateView.as_view(), name="branch_add"),
    path("branches/<int:pk>/", views.BranchDetailView.as_view(), name="branch_detail"),
    path("branches/<int:pk>/edit/", views.BranchUpdateView.as_view(), name="branch_edit"),

    # patients
    path("patients/", views.PatientListView.as_view(), name="patients_list"),
    path("patients/add/", views.PatientCreateView.as_view(), name="patient_add"),
    path("patients/<int:pk>/", views.PatientDetailView.as_view(), name="patient_detail"),
    path("patients/<int:pk>/edit/", views.PatientUpdateView.as_view(), name="patient_edit"),

    # services
    path("services/", views.ServiceListView.as_view(), name="services_list"),
    path("services/add/", views.ServiceCreateView.as_view(), name="service_add"),
    path("services/<int:pk>/", views.ServiceDetailView.as_view(), name="service_detail"),
    path("services/<int:pk>/edit/", views.ServiceUpdateView.as_view(), name="service_edit"),
]
