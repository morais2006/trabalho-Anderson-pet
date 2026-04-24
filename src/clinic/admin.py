from django.contrib import admin
from .models import Customer, Pet, Service, Appointment


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display  = ('full_name', 'email', 'phone', 'created_at')
    search_fields = ('full_name', 'email')
    ordering      = ('full_name',)


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display  = ('name', 'species', 'breed', 'age', 'customer')
    list_filter   = ('species',)
    search_fields = ('name', 'breed', 'customer__full_name')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'price', 'duration_minutes')
    ordering     = ('service_name',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display  = ('pet', 'service', 'appointment_date', 'status')
    list_filter   = ('status',)
    search_fields = ('pet__name', 'service__service_name')
    ordering      = ('-appointment_date',)
