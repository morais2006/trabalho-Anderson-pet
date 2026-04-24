from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, TemplateView
)
from django.urls import reverse_lazy
from django.db.models import Q
from django.shortcuts import render

from .models import Customer, Pet, Service, Appointment
from .forms import (
    CustomerForm, PetForm, ServiceForm, AppointmentForm, AppointmentFilterForm
)


# ──────────────────────────────────────────────────────────────
# Dashboard
# ──────────────────────────────────────────────────────────────
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'clinic/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['total_customers']    = Customer.objects.count()
        ctx['total_pets']         = Pet.objects.count()
        ctx['total_services']     = Service.objects.count()
        ctx['upcoming_appointments'] = (
            Appointment.objects.filter(status='scheduled')
                               .select_related('pet', 'service')[:5]
        )
        return ctx


# ──────────────────────────────────────────────────────────────
# Customers
# ──────────────────────────────────────────────────────────────
class CustomerListView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = 'clinic/customer_list.html'
    context_object_name = 'customers'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(Q(full_name__icontains=q) | Q(email__icontains=q))
        ordering = self.request.GET.get('order', 'full_name')
        if ordering in ('full_name', '-full_name', 'email', '-email', 'created_at', '-created_at'):
            qs = qs.order_by(ordering)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q']     = self.request.GET.get('q', '')
        ctx['order'] = self.request.GET.get('order', 'full_name')
        return ctx


class CustomerCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'clinic/customer_form.html'
    success_url = reverse_lazy('customer_list')


class CustomerUpdateView(LoginRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'clinic/customer_form.html'
    success_url = reverse_lazy('customer_list')


class CustomerDeleteView(LoginRequiredMixin, DeleteView):
    model = Customer
    template_name = 'clinic/customer_confirm_delete.html'
    success_url = reverse_lazy('customer_list')


# ──────────────────────────────────────────────────────────────
# Pets
# ──────────────────────────────────────────────────────────────
class PetListView(LoginRequiredMixin, ListView):
    model = Pet
    template_name = 'clinic/pet_list.html'
    context_object_name = 'pets'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset().select_related('customer')
        q       = self.request.GET.get('q', '').strip()
        species = self.request.GET.get('species', '').strip()
        if q:
            qs = qs.filter(
                Q(name__icontains=q) |
                Q(breed__icontains=q) |
                Q(customer__full_name__icontains=q)
            )
        if species:
            qs = qs.filter(species__iexact=species)
        ordering = self.request.GET.get('order', 'name')
        if ordering in ('name', '-name', 'species', '-species', 'age', '-age'):
            qs = qs.order_by(ordering)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q']       = self.request.GET.get('q', '')
        ctx['species'] = self.request.GET.get('species', '')
        ctx['order']   = self.request.GET.get('order', 'name')
        ctx['species_choices'] = (
            Pet.objects.values_list('species', flat=True).distinct().order_by('species')
        )
        return ctx


class PetCreateView(LoginRequiredMixin, CreateView):
    model = Pet
    form_class = PetForm
    template_name = 'clinic/pet_form.html'
    success_url = reverse_lazy('pet_list')


class PetUpdateView(LoginRequiredMixin, UpdateView):
    model = Pet
    form_class = PetForm
    template_name = 'clinic/pet_form.html'
    success_url = reverse_lazy('pet_list')


class PetDeleteView(LoginRequiredMixin, DeleteView):
    model = Pet
    template_name = 'clinic/pet_confirm_delete.html'
    success_url = reverse_lazy('pet_list')


# ──────────────────────────────────────────────────────────────
# Services
# ──────────────────────────────────────────────────────────────
class ServiceListView(LoginRequiredMixin, ListView):
    model = Service
    template_name = 'clinic/service_list.html'
    context_object_name = 'services'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(service_name__icontains=q)
        ordering = self.request.GET.get('order', 'service_name')
        if ordering in ('service_name', '-service_name', 'price', '-price',
                        'duration_minutes', '-duration_minutes'):
            qs = qs.order_by(ordering)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['q']     = self.request.GET.get('q', '')
        ctx['order'] = self.request.GET.get('order', 'service_name')
        return ctx


class ServiceCreateView(LoginRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'clinic/service_form.html'
    success_url = reverse_lazy('service_list')


class ServiceUpdateView(LoginRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'clinic/service_form.html'
    success_url = reverse_lazy('service_list')


class ServiceDeleteView(LoginRequiredMixin, DeleteView):
    model = Service
    template_name = 'clinic/service_confirm_delete.html'
    success_url = reverse_lazy('service_list')


# ──────────────────────────────────────────────────────────────
# Appointments
# ──────────────────────────────────────────────────────────────
class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'clinic/appointment_list.html'
    context_object_name = 'appointments'
    paginate_by = 10

    def get_queryset(self):
        qs = (
            super().get_queryset()
                   .select_related('pet', 'pet__customer', 'service')
        )
        form = AppointmentFilterForm(self.request.GET)
        if form.is_valid():
            status    = form.cleaned_data.get('status')
            date_from = form.cleaned_data.get('date_from')
            date_to   = form.cleaned_data.get('date_to')
            pet_name  = form.cleaned_data.get('pet_name')
            if status:
                qs = qs.filter(status=status)
            if date_from:
                qs = qs.filter(appointment_date__date__gte=date_from)
            if date_to:
                qs = qs.filter(appointment_date__date__lte=date_to)
            if pet_name:
                qs = qs.filter(pet__name__icontains=pet_name)
        ordering = self.request.GET.get('order', '-appointment_date')
        allowed = ('appointment_date', '-appointment_date', 'status', '-status')
        if ordering in allowed:
            qs = qs.order_by(ordering)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter_form'] = AppointmentFilterForm(self.request.GET)
        ctx['order']       = self.request.GET.get('order', '-appointment_date')
        return ctx


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'clinic/appointment_form.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'clinic/appointment_form.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'clinic/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointment_list')


# ──────────────────────────────────────────────────────────────
# Reports — JOIN queries demonstrated explicitly
# ──────────────────────────────────────────────────────────────
@login_required
def reports_view(request):
    # INNER JOIN: appointments that have a pet, customer, and service
    inner_join_qs = (
        Appointment.objects
                   .select_related('pet', 'pet__customer', 'service')
                   .filter(status=request.GET.get('status', '') or None)
                   if request.GET.get('status')
                   else Appointment.objects.select_related('pet', 'pet__customer', 'service')
    )

    # LEFT JOIN equivalent: all customers, including those with no pets
    # Django annotates None for missing related objects.
    from django.db.models import Prefetch
    customers_with_pets = (
        Customer.objects
                .prefetch_related(
                    Prefetch('pets', queryset=Pet.objects.prefetch_related('appointments'))
                )
                .order_by('full_name')
    )

    # Raw SQL examples for academic display
    inner_join_sql = """
SELECT
    a.id,
    a.appointment_date,
    a.status,
    p.name          AS pet_name,
    c.full_name     AS customer_name,
    s.service_name,
    s.price
FROM appointments a
INNER JOIN pets      p ON p.id = a.pet_id
INNER JOIN customers c ON c.id = p.customer_id
INNER JOIN services  s ON s.id = a.service_id
ORDER BY a.appointment_date DESC;
""".strip()

    left_join_sql = """
SELECT
    c.full_name,
    p.name      AS pet_name,
    p.species,
    a.appointment_date,
    a.status
FROM customers c
LEFT JOIN pets         p ON p.customer_id = c.id
LEFT JOIN appointments a ON a.pet_id      = p.id
ORDER BY c.full_name, p.name;
""".strip()

    return render(request, 'clinic/reports.html', {
        'inner_join_qs':   inner_join_qs,
        'customers_left':  customers_with_pets,
        'inner_join_sql':  inner_join_sql,
        'left_join_sql':   left_join_sql,
        'status_filter':   request.GET.get('status', ''),
        'status_choices':  Appointment.STATUS_CHOICES,
    })
