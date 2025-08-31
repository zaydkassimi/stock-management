# Stock Management System

A Django-based stock management system that allows you to manage products, clients, and suppliers.

## Features

- Secure login system
- Product management (Add, Edit, Delete, View)
- Client management (Add, Edit, Delete, View)
- Supplier management (Add, Edit, Delete, View)
- Stock tracking
- Modern and responsive UI

## Setup Instructions

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser (admin):
```bash
python manage.py createsuperuser
```
Use these credentials:
- Username: admin
- Password: admin

6. Run the development server:
```bash
python manage.py runserver
```

7. Access the application at http://127.0.0.1:8000

## Default Login Credentials

- Username: admin
- Password: admin 