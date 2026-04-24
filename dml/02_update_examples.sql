-- ============================================================
-- DML: UPDATE examples — Pet Care Management System
-- ============================================================

-- Update a customer's phone number
UPDATE customers
   SET phone = '555-0199'
 WHERE email = 'alice@email.com';

-- Increase service price by 10%
UPDATE services
   SET price = ROUND(price * 1.10, 2)
 WHERE service_name = 'Full Grooming';

-- Mark an appointment as completed and add notes
UPDATE appointments
   SET status = 'completed',
       notes  = 'Vaccination completed successfully.'
 WHERE id = 4;

-- Correct a pet's age
UPDATE pets
   SET age = 2
 WHERE name = 'Milo' AND customer_id = 3;
