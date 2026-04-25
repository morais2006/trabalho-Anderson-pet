# 🐾 Pet Care Management System

Sistema web acadêmico desenvolvido em **Python com Django** para a disciplina de **Banco de Dados**.  
O sistema gerencia clientes, pets, serviços e agendamentos de uma clínica veterinária / petshop.

---

## 📋 Sumário

1. [Descrição do Projeto](#1-descrição-do-projeto)
2. [Tecnologias Utilizadas](#2-tecnologias-utilizadas)
3. [Estrutura do Banco de Dados](#3-estrutura-do-banco-de-dados)
4. [Funcionalidades](#4-funcionalidades)
5. [Screenshots](#5-screenshots)
6. [Como Executar](#6-como-executar)
7. [Scripts SQL](#7-scripts-sql)
8. [Explicação dos JOINs](#8-explicação-dos-joins)
9. [Estrutura do Projeto](#9-estrutura-do-projeto)
10. [Vídeo de Demonstração](#10-vídeo-de-demonstração)

---

## 1. Descrição do Projeto

O **Pet Care Management System** é um sistema de gerenciamento para clínicas veterinárias e petshops. Ele permite cadastrar clientes, seus animais de estimação, os serviços oferecidos pela clínica e agendar atendimentos.

O tema foi escolhido por suportar naturalmente múltiplas tabelas relacionadas, consultas com JOIN significativas e operações CRUD completas — atendendo a todos os requisitos da disciplina de Banco de Dados.

---

## 2. Tecnologias Utilizadas

| Camada       | Tecnologia                          |
|--------------|-------------------------------------|
| Backend      | Python 3.x + Django 5               |
| Banco de Dados | PostgreSQL                        |
| Frontend     | HTML5 + Bootstrap 5 + Bootstrap Icons |
| Autenticação | Sistema nativo do Django            |
| Configuração | python-decouple (arquivo `.env`)    |

---

## 3. Estrutura do Banco de Dados

### Tabelas

#### `customers` — Clientes
| Coluna      | Tipo         | Restrição        |
|-------------|--------------|------------------|
| id          | SERIAL       | **PK**           |
| full_name   | VARCHAR(150) | NOT NULL         |
| email       | VARCHAR(254) | NOT NULL, UNIQUE |
| phone       | VARCHAR(20)  |                  |
| created_at  | TIMESTAMP    | DEFAULT NOW()    |

#### `pets` — Animais
| Coluna      | Tipo         | Restrição                  |
|-------------|--------------|----------------------------|
| id          | SERIAL       | **PK**                     |
| customer_id | INTEGER      | **FK → customers.id**      |
| name        | VARCHAR(100) | NOT NULL                   |
| species     | VARCHAR(50)  | NOT NULL                   |
| breed       | VARCHAR(100) |                            |
| age         | INTEGER      | CHECK (age >= 0)           |

#### `services` — Serviços
| Coluna           | Tipo          | Restrição        |
|------------------|---------------|------------------|
| id               | SERIAL        | **PK**           |
| service_name     | VARCHAR(100)  | NOT NULL, UNIQUE |
| price            | NUMERIC(10,2) | NOT NULL >= 0    |
| duration_minutes | INTEGER       | NOT NULL > 0     |

#### `appointments` — Agendamentos
| Coluna           | Tipo      | Restrição                              |
|------------------|-----------|----------------------------------------|
| id               | SERIAL    | **PK**                                 |
| pet_id           | INTEGER   | **FK → pets.id**                       |
| service_id       | INTEGER   | **FK → services.id**                   |
| appointment_date | TIMESTAMP | NOT NULL                               |
| status           | VARCHAR   | scheduled / completed / cancelled      |
| notes            | TEXT       |                                       |

### Relacionamentos

```
customers  ──(1:N)──  pets  ──(1:N)──  appointments  ──(N:1)──  services
```

- Um **cliente** pode ter vários **pets**
- Um **pet** pode ter vários **agendamentos**
- Um **serviço** pode aparecer em vários **agendamentos**

---

## 4. Funcionalidades

### Autenticação
- Tela de login obrigatória
- Logout
- Todas as páginas protegidas por autenticação

### CRUD Completo
- Clientes: criar, listar, editar, excluir
- Pets: criar, listar, editar, excluir
- Serviços: criar, listar, editar, excluir
- Agendamentos: criar, listar, editar, excluir

### Filtros e Ordenação
- Busca por nome, e-mail, raça e dono
- Filtro por status do agendamento (agendado / concluído / cancelado)
- Filtro por intervalo de datas
- Ordenação por múltiplas colunas

### Relatórios com JOIN
- Página `/reports/` com INNER JOIN e LEFT JOIN demonstrados visualmente
- SQL equivalente exibido na tela para referência acadêmica

---

## 5. Screenshots

> Substitua os espaços abaixo por capturas de tela após executar o sistema.

### Tela de Login
![Login](diagrama/screenshots/login.png)

### Dashboard
![Dashboard](diagrama/screenshots/dashboard.png)

### Lista de Agendamentos
![Agendamentos](diagrama/screenshots/appointments.png)

### Relatórios — Consultas JOIN
![Relatórios](diagrama/screenshots/reports.png)

---

## 6. Como Executar

### Pré-requisitos
- Python 3.10 ou superior
- PostgreSQL 14 ou superior
- Git

### Passo a Passo

**1. Clone o repositório**
```bash
git clone <url-do-repositorio>
cd pet-care-management
```

**2. Crie e ative o ambiente virtual**
```bash
# Windows
py -m venv venv
venv\Scripts\activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Crie o banco de dados no SQL Shell (psql)**
```sql
CREATE DATABASE petcare_db;
\q
```

**5. Configure o arquivo `.env`**
```bash
# Windows
copy .env.example src\.env
notepad src\.env
```

Preencha as variáveis:
```env
SECRET_KEY=qualquer-chave-longa-aqui
DEBUG=True
DB_NAME=petcare_db
DB_USER=postgres
DB_PASSWORD=sua_senha_aqui
DB_HOST=localhost
DB_PORT=5432
```

**6. Gere e aplique as migrations**
```bash
cd src
py manage.py makemigrations clinic
py manage.py migrate
```

**7. Carregue os dados de exemplo**
```bash
py manage.py seed_data
```

**8. Inicie o servidor**
```bash
py manage.py runserver
```

Acesse **http://127.0.0.1:8000** no navegador.

### Credenciais padrão
| Campo  | Valor    |
|--------|----------|
| Usuário | `admin` |
| Senha   | `admin123` |

> Django Admin disponível em: **http://127.0.0.1:8000/admin/**

---

## 7. Scripts SQL

### `/ddl` — Definição do Banco
| Arquivo               | Descrição                                              |
|-----------------------|--------------------------------------------------------|
| `01_create_tables.sql`| Criação das 4 tabelas com PKs, FKs, CHECK e índices   |

### `/dml` — Manipulação de Dados
| Arquivo                | Descrição                                      |
|------------------------|------------------------------------------------|
| `01_insert_data.sql`   | INSERTs de exemplo para todas as tabelas       |
| `02_update_examples.sql` | Exemplos de UPDATE (telefone, preço, status) |
| `03_delete_examples.sql` | DELETEs demonstrando proteção por FK        |

### `/dql` — Consultas
| Arquivo          | Descrição                                                        |
|------------------|------------------------------------------------------------------|
| `01_queries.sql` | SELECTs com filtros, ORDER BY, INNER JOIN, LEFT JOIN e GROUP BY |

---

## 8. Explicação dos JOINs

### INNER JOIN
Retorna **apenas os registros que possuem correspondência em todas as tabelas** envolvidas.  
No sistema: somente agendamentos onde o pet, o cliente e o serviço existem.

```sql
SELECT
    a.id,
    a.appointment_date,
    a.status,
    p.name          AS pet_name,
    c.full_name     AS customer_name,
    s.service_name,
    s.price
FROM appointments a
INNER JOIN pets      p ON p.id = a.pet_id
INNER JOIN customers c ON c.id = p.customer_id
INNER JOIN services  s ON s.id = a.service_id
ORDER BY a.appointment_date DESC;
```

> Clientes sem agendamentos **não aparecem** neste resultado.

---

### LEFT JOIN
Retorna **todos os registros da tabela da esquerda**, preenchendo com NULL onde não há correspondência à direita.  
No sistema: todos os clientes aparecem, mesmo os que não possuem pets ou agendamentos.

```sql
SELECT
    c.full_name,
    p.name      AS pet_name,
    p.species,
    a.appointment_date,
    a.status
FROM customers c
LEFT JOIN pets         p ON p.customer_id = c.id
LEFT JOIN appointments a ON a.pet_id      = p.id
ORDER BY c.full_name, p.name;
```

> O cliente **Frank Oliveira** (sem pets) aparece com valores NULL — demonstração clássica do LEFT JOIN.

A página **Relatórios** (`/reports/`) exibe ambas as consultas visualmente com o SQL correspondente.

---

## 9. Estrutura do Projeto

```
pet-care-management/
├── diagrama/
│   └── relationships.md        ← Diagrama ER em texto e ASCII
├── ddl/
│   └── 01_create_tables.sql    ← Criação das tabelas
├── dml/
│   ├── 01_insert_data.sql      ← Dados de exemplo
│   ├── 02_update_examples.sql  ← Exemplos de UPDATE
│   └── 03_delete_examples.sql  ← Exemplos de DELETE
├── dql/
│   └── 01_queries.sql          ← Consultas SELECT, JOIN, GROUP BY
├── src/
│   ├── manage.py
│   ├── .env                    ← Variáveis de ambiente (não versionar)
│   ├── petcare/                ← Configurações do projeto Django
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── clinic/                 ← Aplicação principal
│       ├── models.py           ← Modelos (Customer, Pet, Service, Appointment)
│       ├── views.py            ← Views com CRUD e relatórios
│       ├── urls.py             ← Rotas da aplicação
│       ├── forms.py            ← Formulários com validação
│       ├── admin.py            ← Registro no painel admin
│       ├── management/
│       │   └── commands/
│       │       └── seed_data.py ← Comando para popular o banco
│       └── templates/clinic/
│           ├── base.html
│           ├── login.html
│           ├── dashboard.html
│           ├── customer_list/form/confirm_delete.html
│           ├── pet_list/form/confirm_delete.html
│           ├── service_list/form/confirm_delete.html
│           ├── appointment_list/form/confirm_delete.html
│           └── reports.html
├── requirements.txt
├── .env.example
└── README.md
```

---

## 10. Vídeo de Demonstração

> 📹 Link do vídeo:(https://youtu.be/kbVLOKSrDB8)

---

Desenvolvido para fins acadêmicos — Disciplina de Banco de Dados.
