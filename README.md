# ZEVORA — Simple E-Commerce Store (CodeAlpha Task 1)

A Django-based e-commerce storefront built for the CodeAlpha Full Stack Development Internship.

## Features
- Product catalog listing and product detail views
- Session-based shopping cart with live item count
- Guest and authenticated checkout flow
- Order and OrderItem persistence in SQLite with automatic stock decrement
- Django Admin management for Products, Orders, and OrderItems

## Tech Stack
- Python, Django, SQLite, HTML/CSS

## Local Setup
1. Create and activate a virtual environment (`venv`).
2. Navigate to `config`: `cd config`
3. Apply migrations: `python manage.py migrate`
4. Run the server: `python manage.py runserver`
5. Open `http://127.0.0.1:8000/`