from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('',          views.DashboardView.as_view(), name='home'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),

    # Customers
    path('customers/',              views.CustomerListView.as_view(),   name='customer_list'),
    path('customers/new/',          views.CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/edit/',views.CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', views.CustomerDeleteView.as_view(), name='customer_delete'),

    # Pets
    path('pets/',               views.PetListView.as_view(),   name='pet_list'),
    path('pets/new/',           views.PetCreateView.as_view(), name='pet_create'),
    path('pets/<int:pk>/edit/', views.PetUpdateView.as_view(), name='pet_update'),
    path('pets/<int:pk>/delete/', views.PetDeleteView.as_view(), name='pet_delete'),

    # Services
    path('services/',               views.ServiceListView.as_view(),   name='service_list'),
    path('services/new/',           views.ServiceCreateView.as_view(), name='service_create'),
    path('services/<int:pk>/edit/', views.ServiceUpdateView.as_view(), name='service_update'),
    path('services/<int:pk>/delete/', views.ServiceDeleteView.as_view(), name='service_delete'),

    # Appointments
    path('appointments/',               views.AppointmentListView.as_view(),   name='appointment_list'),
    path('appointments/new/',           views.AppointmentCreateView.as_view(), name='appointment_create'),
    path('appointments/<int:pk>/edit/', views.AppointmentUpdateView.as_view(), name='appointment_update'),
    path('appointments/<int:pk>/delete/', views.AppointmentDeleteView.as_view(), name='appointment_delete'),

    # Reports
    path('reports/', views.reports_view, name='reports'),
]
