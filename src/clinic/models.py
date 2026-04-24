from django.db import models


class Customer(models.Model):
    full_name  = models.CharField(max_length=150)
    email      = models.EmailField(unique=True)
    phone      = models.CharField(max_length=20, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['full_name']
        db_table = 'customers'

    def __str__(self):
        return self.full_name


class Pet(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='pets',
        db_column='customer_id',
    )
    name    = models.CharField(max_length=100)
    species = models.CharField(max_length=50)
    breed   = models.CharField(max_length=100, blank=True, default='')
    age     = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        ordering = ['name']
        db_table = 'pets'

    def __str__(self):
        return f'{self.name} ({self.species})'


class Service(models.Model):
    service_name     = models.CharField(max_length=100, unique=True)
    price            = models.DecimalField(max_digits=10, decimal_places=2)
    duration_minutes = models.PositiveIntegerField()

    class Meta:
        ordering = ['service_name']
        db_table = 'services'

    def __str__(self):
        return self.service_name


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    pet      = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='appointments',
        db_column='pet_id',
    )
    service  = models.ForeignKey(
        Service,
        on_delete=models.PROTECT,
        related_name='appointments',
        db_column='service_id',
    )
    appointment_date = models.DateTimeField()
    status           = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes            = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['-appointment_date']
        db_table = 'appointments'

    def __str__(self):
        return f'{self.pet.name} — {self.service.service_name} on {self.appointment_date:%Y-%m-%d}'
