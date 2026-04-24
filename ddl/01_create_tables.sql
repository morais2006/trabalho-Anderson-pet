-- ============================================================
-- DDL: Pet Care Management System
-- Database: PostgreSQL
-- ============================================================

-- Create the database (run this separately as a superuser)
-- CREATE DATABASE petcare_db;
-- \c petcare_db

-- ============================================================
-- TABLE: customers
-- ============================================================
CREATE TABLE IF NOT EXISTS customers (
    id          SERIAL PRIMARY KEY,
    full_name   VARCHAR(150)        NOT NULL,
    email       VARCHAR(254)        NOT NULL UNIQUE,
    phone       VARCHAR(20),
    created_at  TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================================
-- TABLE: pets
-- ============================================================
CREATE TABLE IF NOT EXISTS pets (
    id          SERIAL PRIMARY KEY,
    customer_id INTEGER             NOT NULL,
    name        VARCHAR(100)        NOT NULL,
    species     VARCHAR(50)         NOT NULL,
    breed       VARCHAR(100),
    age         INTEGER             CHECK (age >= 0),

    CONSTRAINT fk_pet_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers (id)
        ON DELETE CASCADE
);

-- ============================================================
-- TABLE: services
-- ============================================================
CREATE TABLE IF NOT EXISTS services (
    id                SERIAL PRIMARY KEY,
    service_name      VARCHAR(100)        NOT NULL UNIQUE,
    price             NUMERIC(10, 2)      NOT NULL CHECK (price >= 0),
    duration_minutes  INTEGER             NOT NULL CHECK (duration_minutes > 0)
);

-- ============================================================
-- TABLE: appointments
-- ============================================================
CREATE TABLE IF NOT EXISTS appointments (
    id                SERIAL PRIMARY KEY,
    pet_id            INTEGER             NOT NULL,
    service_id        INTEGER             NOT NULL,
    appointment_date  TIMESTAMP WITH TIME ZONE NOT NULL,
    status            VARCHAR(20)         NOT NULL DEFAULT 'scheduled'
                          CHECK (status IN ('scheduled', 'completed', 'cancelled')),
    notes             TEXT,

    CONSTRAINT fk_appointment_pet
        FOREIGN KEY (pet_id)
        REFERENCES pets (id)
        ON DELETE CASCADE,

    CONSTRAINT fk_appointment_service
        FOREIGN KEY (service_id)
        REFERENCES services (id)
        ON DELETE RESTRICT
);

-- ============================================================
-- Indexes for common lookups
-- ============================================================
CREATE INDEX IF NOT EXISTS idx_pets_customer_id       ON pets (customer_id);
CREATE INDEX IF NOT EXISTS idx_appointments_pet_id    ON appointments (pet_id);
CREATE INDEX IF NOT EXISTS idx_appointments_service_id ON appointments (service_id);
CREATE INDEX IF NOT EXISTS idx_appointments_date       ON appointments (appointment_date);
CREATE INDEX IF NOT EXISTS idx_appointments_status     ON appointments (status);
