"""
Management command to populate the database with sample data.
Usage:  python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from clinic.models import Customer, Pet, Service, Appointment
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    help = 'Load sample data for the Pet Care Management System'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data…')

        # Admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@petcare.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('  Created superuser  admin / admin123'))

        # Customers
        customers_data = [
            ('Alice Johnson',  'alice@email.com',  '555-0101'),
            ('Bob Martinez',   'bob@email.com',    '555-0102'),
            ('Carol White',    'carol@email.com',  '555-0103'),
            ('David Kim',      'david@email.com',  '555-0104'),
            ('Eva Santos',     'eva@email.com',    '555-0105'),
            ('Frank Oliveira', 'frank@email.com',  '555-0106'),  # no pets — LEFT JOIN demo
        ]
        customers = {}
        for name, email, phone in customers_data:
            c, _ = Customer.objects.get_or_create(email=email, defaults={'full_name': name, 'phone': phone})
            customers[name] = c

        # Services
        services_data = [
            ('Veterinary Consultation', 80.00,  30),
            ('Full Grooming',           60.00,  90),
            ('Vaccination',             45.00,  20),
            ('Dental Cleaning',        120.00,  60),
            ('Microchipping',           35.00,  15),
        ]
        services = {}
        for name, price, dur in services_data:
            s, _ = Service.objects.get_or_create(service_name=name,
                                                  defaults={'price': price, 'duration_minutes': dur})
            services[name] = s

        # Pets
        pets_data = [
            ('Alice Johnson',  'Bella',    'Dog', 'Golden Retriever', 3),
            ('Alice Johnson',  'Shadow',   'Cat', 'Siamese',           5),
            ('Bob Martinez',   'Max',      'Dog', 'German Shepherd',   2),
            ('Carol White',    'Luna',     'Cat', 'Persian',           4),
            ('Carol White',    'Milo',     'Dog', 'Beagle',            1),
            ('David Kim',      'Coco',     'Dog', 'Poodle',            6),
            ('Eva Santos',     'Whiskers', 'Cat', 'Maine Coon',        3),
        ]
        pets = {}
        for owner, name, species, breed, age in pets_data:
            p, _ = Pet.objects.get_or_create(
                customer=customers[owner], name=name,
                defaults={'species': species, 'breed': breed, 'age': age}
            )
            pets[name] = p

        # Appointments
        now = timezone.now()
        appts_data = [
            ('Bella',    'Veterinary Consultation', -11, 'completed', 'Annual check-up. All good.'),
            ('Bella',    'Vaccination',              -6,  'completed', 'Rabies booster applied.'),
            ('Shadow',   'Full Grooming',            -1,  'scheduled', ''),
            ('Max',      'Veterinary Consultation',   1,  'scheduled', 'First visit.'),
            ('Luna',     'Dental Cleaning',          -3,  'completed', 'Mild tartar buildup removed.'),
            ('Milo',     'Full Grooming',             4,  'scheduled', ''),
            ('Coco',     'Veterinary Consultation',   0,  'cancelled', 'Owner cancelled last minute.'),
            ('Whiskers', 'Microchipping',             9,  'scheduled', 'New microchip registration.'),
        ]
        for pet_name, svc_name, delta_days, status, notes in appts_data:
            appt_date = now + timedelta(days=delta_days)
            Appointment.objects.get_or_create(
                pet=pets[pet_name], service=services[svc_name],
                defaults={'appointment_date': appt_date, 'status': status, 'notes': notes}
            )

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
        self.stdout.write('  Login with:  admin / admin123')
