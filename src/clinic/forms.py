from django import forms
from .models import Customer, Pet, Service, Appointment


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['full_name', 'email', 'phone']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email':     forms.EmailInput(attrs={'class': 'form-control'}),
            'phone':     forms.TextInput(attrs={'class': 'form-control'}),
        }


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['customer', 'name', 'species', 'breed', 'age']
        widgets = {
            'customer': forms.Select(attrs={'class': 'form-select'}),
            'name':     forms.TextInput(attrs={'class': 'form-control'}),
            'species':  forms.TextInput(attrs={'class': 'form-control'}),
            'breed':    forms.TextInput(attrs={'class': 'form-control'}),
            'age':      forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['service_name', 'price', 'duration_minutes']
        widgets = {
            'service_name':     forms.TextInput(attrs={'class': 'form-control'}),
            'price':            forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['pet', 'service', 'appointment_date', 'status', 'notes']
        widgets = {
            'pet':              forms.Select(attrs={'class': 'form-select'}),
            'service':          forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'}
            ),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'notes':  forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# Simple search / filter forms (GET, not bound to a model)
class AppointmentFilterForm(forms.Form):
    STATUS_CHOICES = [('', 'All statuses')] + list(Appointment.STATUS_CHOICES)

    status       = forms.ChoiceField(choices=STATUS_CHOICES, required=False,
                                     widget=forms.Select(attrs={'class': 'form-select'}))
    date_from    = forms.DateField(required=False,
                                   widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    date_to      = forms.DateField(required=False,
                                   widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    pet_name     = forms.CharField(required=False,
                                   widget=forms.TextInput(attrs={'class': 'form-control',
                                                                  'placeholder': 'Pet name…'}))
