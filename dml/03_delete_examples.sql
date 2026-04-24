-- ============================================================
-- DML: DELETE examples — Pet Care Management System
-- ============================================================

-- Delete a specific appointment (cancelled ones are safe to remove)
DELETE FROM appointments
 WHERE status = 'cancelled';

-- Delete a service that is no longer offered
-- (will fail if existing appointments reference it — intentional FK protection)
-- DELETE FROM services WHERE service_name = 'Microchipping';

-- Delete a customer (CASCADE will remove their pets and appointments)
-- USE WITH CARE — shown here for academic demonstration only
-- DELETE FROM customers WHERE email = 'frank@email.com';

-- Safe: remove a pet that has no future appointments
DELETE FROM pets
 WHERE name = 'Coco'
   AND NOT EXISTS (
       SELECT 1 FROM appointments a
        WHERE a.pet_id = pets.id
          AND a.status = 'scheduled'
   );
