# FastAPI Business Data Platform

A structured REST API built with **FastAPI** and **PostgreSQL** for managing and analyzing a Classic Models-style business database.

Developed as part of the **FUSE Machine AI Fellowship**.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python\&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?logo=fastapi\&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?logo=postgresql\&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker\&logoColor=white)

---

## Overview

The **FastAPI Business Data Platform** is a backend service for managing core business entities such as customers, orders, products, employees, offices, payments, order details, and product lines.

The project demonstrates:

* REST API development with FastAPI
* Relational database design with PostgreSQL
* SQLAlchemy ORM integration
* Pydantic data validation
* Concurrent aggregation of business metrics
* Docker-based database setup
* Environment-based configuration and application logging

### Architecture

```text
┌──────────────┐      HTTP      ┌─────────────┐     SQLAlchemy     ┌─────────────┐
│ Client /     │ <────────────> │  FastAPI    │ <────────────────> │ PostgreSQL  │
│ Swagger UI   │                │  Application│                    │  (Docker)   │
└──────────────┘                └─────────────┘                    └─────────────┘
```

---

## Features

### Customer Management

* Create, read, update, and delete customer records
* Paginated customer listing
* Retrieve individual customers by ID

### Business Metrics

* Customer count
* Order count
* Product count
* Employee count
* Office count
* Payment count
* Order detail count
* Product line count
* Combined business statistics using concurrent execution

### Database & Validation

* PostgreSQL relational database
* SQLAlchemy ORM
* Pre-seeded business data
* Pydantic request and response validation

### Configuration & Logging

* Environment-based configuration
* Centralized database configuration
* Application logging for diagnostics

---

## Tech Stack

| Category         | Technology    |
| ---------------- | ------------- |
| Language         | Python 3.10+  |
| Framework        | FastAPI       |
| Database         | PostgreSQL 15 |
| ORM              | SQLAlchemy    |
| Validation       | Pydantic      |
| Server           | Uvicorn       |
| Containerization | Docker        |
| Configuration    | python-dotenv |

---

## Project Structure

```text
02-fastapi-business-platform/
├── app/
│   ├── main.py              # Application entry point
│   ├── router.py            # API endpoint definitions
│   ├── crud.py              # Database operations
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── database.py          # Database connection and sessions
│   └── logger.py            # Logging configuration
│
├── docker-compose.yml       # PostgreSQL container configuration
├── requirements.txt         # Python dependencies
├── seed.sql                 # Database seed data
├── .gitignore
└── README.md
```

---

## API Endpoints

### Customer Management

| Method | Endpoint                   | Description                  |
| ------ | -------------------------- | ---------------------------- |
| GET    | `/customers`               | Retrieve paginated customers |
| GET    | `/customers/{customer_id}` | Retrieve a customer by ID    |
| POST   | `/customers`               | Create a new customer        |
| PUT    | `/customers/{customer_id}` | Update a customer            |
| DELETE | `/customers/{customer_id}` | Delete a customer            |

### Business Analytics

| Method | Endpoint              | Description                        |
| ------ | --------------------- | ---------------------------------- |
| GET    | `/customers/count`    | Get total customer count           |
| GET    | `/orders/count`       | Get total order count              |
| GET    | `/products/count`     | Get total product count            |
| GET    | `/employees/count`    | Get total employee count           |
| GET    | `/offices/count`      | Get total office count             |
| GET    | `/payments/count`     | Get total payment count            |
| GET    | `/orderdetails/count` | Get total order detail count       |
| GET    | `/productlines/count` | Get total product line count       |
| GET    | `/overall_counts`     | Get counts across all major tables |

---

## Setup & Installation

### Prerequisites

Make sure you have installed:

* Python 3.10 or higher
* Docker
* Docker Compose

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd 02-fastapi-business-platform
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/business_db
```

Use the database credentials configured in your Docker setup.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

Verify that the container is running:

```bash
docker compose ps
```

### 6. Start the FastAPI Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

## Database

The application uses **PostgreSQL** as its relational database and **SQLAlchemy** for database interaction.

The database contains business entities including:

* Customers
* Orders
* Order Details
* Products
* Product Lines
* Employees
* Offices
* Payments

The `seed.sql` file provides the initial database data.

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Building REST APIs with FastAPI
* Designing relational data models with PostgreSQL
* Using SQLAlchemy ORM for database operations
* Implementing request and response validation with Pydantic
* Working with concurrent task execution using `asyncio`
* Managing database connections and sessions
* Containerizing PostgreSQL with Docker
* Implementing environment-based configuration
* Structuring a modular backend application

---

## Author

**Ushakiran Kandel**
*FUSE Machine AI Fellowship*
