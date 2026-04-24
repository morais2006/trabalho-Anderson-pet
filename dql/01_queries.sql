-- ============================================================
-- DQL: SELECT queries — Pet Care Management System
-- ============================================================

-- ------------------------------------------------------------
-- 1. Simple SELECT with ordering
-- ------------------------------------------------------------
-- All customers ordered alphabetically
SELECT id, full_name, email, phone, created_at
  FROM customers
 ORDER BY full_name ASC;

-- All services ordered by price descending
SELECT id, service_name, price, duration_minutes
  FROM services
 ORDER BY price DESC;

-- ------------------------------------------------------------
-- 2. Filter examples
-- ------------------------------------------------------------
-- Appointments with status = 'scheduled'
SELECT id, pet_id, service_id, appointment_date, status
  FROM appointments
 WHERE status = 'scheduled'
 ORDER BY appointment_date ASC;

-- Appointments in a date range
SELECT id, pet_id, appointment_date, status
  FROM appointments
 WHERE appointment_date BETWEEN '2026-04-01' AND '2026-04-30'
 ORDER BY appointment_date;

-- Pets of a specific species
SELECT id, name, species, breed, age
  FROM pets
 WHERE species = 'Dog'
 ORDER BY name;

-- ------------------------------------------------------------
-- 3. INNER JOIN — Appointments with full context
--    Shows only appointments that have matching pet, customer,
--    and service records (all FKs satisfied).
-- ------------------------------------------------------------
SELECT
    a.id                           AS appointment_id,
    a.appointment_date,
    a.status,
    a.notes,
    p.name                         AS pet_name,
    p.species,
    c.full_name                    AS customer_name,
    c.phone                        AS customer_phone,
    s.service_name,
    s.price,
    s.duration_minutes
  FROM appointments a
  INNER JOIN pets     p ON p.id = a.pet_id
  INNER JOIN customers c ON c.id = p.customer_id
  INNER JOIN services  s ON s.id = a.service_id
 ORDER BY a.appointment_date DESC;

-- INNER JOIN filtered to completed appointments only
SELECT
    a.id,
    a.appointment_date,
    p.name   AS pet_name,
    c.full_name AS customer_name,
    s.service_name,
    s.price
  FROM appointments a
  INNER JOIN pets      p ON p.id = a.pet_id
  INNER JOIN customers c ON c.id = p.customer_id
  INNER JOIN services  s ON s.id = a.service_id
 WHERE a.status = 'completed'
 ORDER BY a.appointment_date DESC;

-- ------------------------------------------------------------
-- 4. LEFT JOIN — All customers, even those without pets
--    Customers with no pets will show NULL in pet columns.
-- ------------------------------------------------------------
SELECT
    c.id                  AS customer_id,
    c.full_name,
    c.email,
    c.phone,
    p.id                  AS pet_id,
    p.name                AS pet_name,
    p.species,
    p.breed
  FROM customers c
  LEFT JOIN pets p ON p.customer_id = c.id
 ORDER BY c.full_name, p.name;

-- LEFT JOIN extended: customers → pets → appointments
-- Customers with no pets show NULLs; pets with no appointments show NULLs.
SELECT
    c.full_name            AS customer_name,
    p.name                 AS pet_name,
    p.species,
    a.appointment_date,
    a.status,
    s.service_name
  FROM customers c
  LEFT JOIN pets         p ON p.customer_id = c.id
  LEFT JOIN appointments a ON a.pet_id      = p.id
  LEFT JOIN services     s ON s.id          = a.service_id
 ORDER BY c.full_name, p.name, a.appointment_date;

-- ------------------------------------------------------------
-- 5. Aggregation examples
-- ------------------------------------------------------------
-- Number of pets per customer
SELECT
    c.full_name,
    COUNT(p.id) AS total_pets
  FROM customers c
  LEFT JOIN pets p ON p.customer_id = c.id
 GROUP BY c.id, c.full_name
 ORDER BY total_pets DESC;

-- Revenue per service (completed appointments)
SELECT
    s.service_name,
    COUNT(a.id)    AS times_performed,
    SUM(s.price)   AS total_revenue
  FROM services s
  INNER JOIN appointments a ON a.service_id = s.id
 WHERE a.status = 'completed'
 GROUP BY s.id, s.service_name
 ORDER BY total_revenue DESC;
