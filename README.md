# SmartCafe Backend

SmartCafe is a restaurant management backend built with Django REST Framework.  
It supports menu management, table booking, dine-in orders, delivery orders, JWT authentication, role-based access control, and API documentation.

## Features

- User registration and JWT login
- Customer profile API
- Menu listing with search, filter, ordering, and pagination
- Table booking with capacity validation
- Duplicate booking prevention
- Available table suggestions
- Dine-in and delivery order management
- Automatic order total calculation
- Staff-only order and booking status updates
- Role-based permissions
- Swagger API documentation

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite / PostgreSQL-ready
- Swagger / drf-spectacular
- Git & GitHub

## Project Modules

```text
users       - Custom user model
menu        - Menu item management
bookings    - Table and booking management
orders      - Order and order item management
api         - Serializers, viewsets, permissions, API routes
config      - Django project settings

API Endpoints

Authentication

POST /api/register/
POST /api/token/
POST /api/token/refresh/
GET  /api/profile/

Menu

GET    /api/menu-items/
POST   /api/menu-items/
PUT    /api/menu-items/{id}/
DELETE /api/menu-items/{id}/

Bookings

GET   /api/bookings/
POST  /api/bookings/
PATCH /api/bookings/{id}/update-status/

Orders

GET   /api/orders/
POST  /api/orders/
PATCH /api/orders/{id}/update-status/

API Documentation

After running the server, visit:

http://127.0.0.1:8000/api/docs/
Setup Instructions

Clone the repository:

git clone https://github.com/Gayathrisanthosh978/cafe-backend.git
cd cafe-backend

Create virtual environment:
python -m venv venv
venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run migrations:

python manage.py migrate

Create superuser:

python manage.py createsuperuser

Run server:

python manage.py runserver


