# Entity-Relationship Description — Pet Care Management System

## Entities and Attributes

### customers
| Column     | Type        | Constraint     |
|------------|-------------|----------------|
| id         | SERIAL      | PK             |
| full_name  | VARCHAR(150)| NOT NULL       |
| email      | VARCHAR(254)| NOT NULL UNIQUE|
| phone      | VARCHAR(20) |                |
| created_at | TIMESTAMP   | DEFAULT NOW()  |

### pets
| Column      | Type        | Constraint          |
|-------------|-------------|---------------------|
| id          | SERIAL      | PK                  |
| customer_id | INTEGER     | FK → customers.id   |
| name        | VARCHAR(100)| NOT NULL            |
| species     | VARCHAR(50) | NOT NULL            |
| breed       | VARCHAR(100)|                     |
| age         | INTEGER     | CHECK >= 0          |

### services
| Column           | Type          | Constraint     |
|------------------|---------------|----------------|
| id               | SERIAL        | PK             |
| service_name     | VARCHAR(100)  | NOT NULL UNIQUE|
| price            | NUMERIC(10,2) | NOT NULL >= 0  |
| duration_minutes | INTEGER       | NOT NULL > 0   |

### appointments
| Column           | Type      | Constraint                            |
|------------------|-----------|---------------------------------------|
| id               | SERIAL    | PK                                    |
| pet_id           | INTEGER   | FK → pets.id                          |
| service_id       | INTEGER   | FK → services.id                      |
| appointment_date | TIMESTAMP | NOT NULL                              |
| status           | VARCHAR   | scheduled / completed / cancelled     |
| notes            | TEXT      |                                       |

---

## Relationships

```
customers  1 ──── N  pets
   │
   └─ One customer can own many pets.
      A pet belongs to exactly one customer.
      (customer_id FK in pets)

pets  1 ──── N  appointments
   │
   └─ One pet can have many appointments.
      An appointment belongs to exactly one pet.
      (pet_id FK in appointments)

services  1 ──── N  appointments
   │
   └─ One service can be requested in many appointments.
      An appointment requests exactly one service.
      (service_id FK in appointments)
```

---

## ASCII ER Diagram

```
┌──────────────┐        ┌──────────────┐        ┌─────────────────┐
│  customers   │        │     pets     │        │  appointments   │
│──────────────│        │──────────────│        │─────────────────│
│ id (PK)      │1     N │ id (PK)      │1     N │ id (PK)         │
│ full_name    │────────│ customer_id  │────────│ pet_id (FK)     │
│ email        │        │   (FK)       │        │ service_id (FK) │
│ phone        │        │ name         │        │ appointment_date │
│ created_at   │        │ species      │        │ status          │
└──────────────┘        │ breed        │        │ notes           │
                        │ age          │        └────────┬────────┘
                        └──────────────┘                 │ N
                                                         │
                                                   ┌─────┴──────┐
                                                   │  services  │
                                                   │────────────│
                                                   │ id (PK)  1 │
                                                   │ service_   │
                                                   │  name      │
                                                   │ price      │
                                                   │ duration_  │
                                                   │  minutes   │
                                                   └────────────┘
```

---

## Cardinality Summary

| Relationship             | Type | Description                              |
|--------------------------|------|------------------------------------------|
| customers → pets         | 1:N  | A customer can have many pets            |
| pets → appointments      | 1:N  | A pet can have many appointments         |
| services → appointments  | 1:N  | A service appears in many appointments   |
