from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.db.models import Q

from .models import Doctor, Branch, Patient, Service
from .forms import DoctorForm, BranchForm, PatientForm, ServiceForm

# ----------------------------
# Login / Logout
# ----------------------------
class ClinicLoginView(LoginView):
    template_name = "clinic/login.html"
    redirect_authenticated_user = True
    # После успешного входа пользователя отправляем на /home/
    def get_success_url(self):
        return reverse_lazy("clinic:home")


class ClinicLogoutView(LogoutView):
    next_page = reverse_lazy("clinic:login")


# ----------------------------
# Главная страница
# ----------------------------
class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "clinic/home.html"


# ----------------------------
# Doctors
# ----------------------------
class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = "clinic/doctors_list.html"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related("branch").prefetch_related("services")
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(
                Q(first_name__icontains=q) |
                Q(last_name__icontains=q) |
                Q(specialization__icontains=q)
            )
        return qs.order_by("last_name", "first_name")


class DoctorDetailView(LoginRequiredMixin, DetailView):
    model = Doctor
    template_name = "clinic/doctor_detail.html"


class DoctorCreateView(LoginRequiredMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = "clinic/doctor_form.html"


class DoctorUpdateView(LoginRequiredMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = "clinic/doctor_form.html"


# ----------------------------
# Branches
# ----------------------------
class BranchListView(LoginRequiredMixin, ListView):
    model = Branch
    template_name = "clinic/branches_list.html"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(address__icontains=q))
        return qs.order_by("name")


class BranchDetailView(LoginRequiredMixin, DetailView):
    model = Branch
    template_name = "clinic/branch_detail.html"


class BranchCreateView(LoginRequiredMixin, CreateView):
    model = Branch
    form_class = BranchForm
    template_name = "clinic/branch_form.html"


class BranchUpdateView(LoginRequiredMixin, UpdateView):
    model = Branch
    form_class = BranchForm
    template_name = "clinic/branch_form.html"


# ----------------------------
# Patients
# ----------------------------
class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = "clinic/patients_list.html"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related("primary_branch")
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(
                Q(first_name__icontains=q) |
                Q(last_name__icontains=q) |
                Q(phone__icontains=q) |
                Q(email__icontains=q)
            )
        return qs.order_by("last_name", "first_name")


class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = "clinic/patient_detail.html"


class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientForm
    template_name = "clinic/patient_form.html"


class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientForm
    template_name = "clinic/patient_form.html"


# ----------------------------
# Services
# ----------------------------
class ServiceListView(LoginRequiredMixin, ListView):
    model = Service
    template_name = "clinic/services_list.html"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
        return qs.order_by("name")


class ServiceDetailView(LoginRequiredMixin, DetailView):
    model = Service
    template_name = "clinic/service_detail.html"


class ServiceCreateView(LoginRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = "clinic/service_form.html"


class ServiceUpdateView(LoginRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = "clinic/service_form.html"
