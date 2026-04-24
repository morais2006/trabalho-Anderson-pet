-- ============================================================
-- DML: INSERT sample data — Pet Care Management System
-- ============================================================

-- Customers (includes one with no pets to demonstrate LEFT JOIN)
INSERT INTO customers (full_name, email, phone) VALUES
    ('Alice Johnson',   'alice@email.com',   '555-0101'),
    ('Bob Martinez',    'bob@email.com',     '555-0102'),
    ('Carol White',     'carol@email.com',   '555-0103'),
    ('David Kim',       'david@email.com',   '555-0104'),
    ('Eva Santos',      'eva@email.com',     '555-0105'),
    ('Frank Oliveira',  'frank@email.com',   '555-0106');
-- Note: Frank Oliveira has no pets → will appear only in LEFT JOIN result

-- Services
INSERT INTO services (service_name, price, duration_minutes) VALUES
    ('Veterinary Consultation', 80.00,  30),
    ('Full Grooming',           60.00,  90),
    ('Vaccination',             45.00,  20),
    ('Dental Cleaning',        120.00, 60),
    ('Microchipping',           35.00,  15);

-- Pets (customers 1-5 each have at least one pet; customer 6 has none)
INSERT INTO pets (customer_id, name, species, breed, age) VALUES
    (1, 'Bella',   'Dog', 'Golden Retriever', 3),
    (1, 'Shadow',  'Cat', 'Siamese',           5),
    (2, 'Max',     'Dog', 'German Shepherd',   2),
    (3, 'Luna',    'Cat', 'Persian',           4),
    (3, 'Milo',    'Dog', 'Beagle',            1),
    (4, 'Coco',    'Dog', 'Poodle',            6),
    (5, 'Whiskers','Cat', 'Maine Coon',        3);

-- Appointments
INSERT INTO appointments (pet_id, service_id, appointment_date, status, notes) VALUES
    (1, 1, '2026-04-10 09:00:00-03', 'completed', 'Annual check-up. All good.'),
    (1, 3, '2026-04-15 10:30:00-03', 'completed', 'Rabies booster applied.'),
    (2, 2, '2026-04-20 14:00:00-03', 'scheduled', NULL),
    (3, 1, '2026-04-22 11:00:00-03', 'scheduled', 'First visit.'),
    (4, 4, '2026-04-18 09:30:00-03', 'completed', 'Mild tartar buildup removed.'),
    (5, 2, '2026-04-25 15:00:00-03', 'scheduled', NULL),
    (6, 1, '2026-04-21 10:00:00-03', 'cancelled', 'Owner cancelled last minute.'),
    (7, 5, '2026-04-30 08:00:00-03', 'scheduled', 'New microchip registration.');
