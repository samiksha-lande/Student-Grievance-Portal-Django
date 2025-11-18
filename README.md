# Student Grievance Portal (Django) - MySQL

**Author:** Samiksha Lande

## Overview
This is a Django-based Student Grievance Appraisal System implementing:
- Student registration & login
- Submit grievance
- Track grievance status
- Admin panel to view and update grievance status

## Stack
- Python, Django
- MySQL (configured)
- Bootstrap 5 (CDN)

## MySQL Configuration (Included)
The project settings are pre-configured to use the database:
- NAME: grievance_db
- USER: root
- PASSWORD: 2004@Samu
- HOST: localhost
- PORT: 3306

**Important:** For security, remove credentials before publishing to a public repo or use environment variables.

## Setup (Local)
1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # If mysqlclient fails, install pymysql and update settings:
   pip install pymysql
   ```
3. Create MySQL database:
   ```sql
   CREATE DATABASE grievance_db;
   ```
4. Run migrations & create admin:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```
   Use admin / admin123 (or your own)
5. Run server:
   ```bash
   python manage.py runserver
   ```

## Default Admin (for demo)
- Username: admin
- Password: admin123

## GitHub / Submission Steps
1. Initialize git and push:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Student Grievance Portal"
   git branch -M main
   git remote add origin https://github.com/samiksha-lande/Student-Grievance-Portal-Django.git
   git push -u origin main
   ```

## Notes
- The project is kept intentionally simple to match the resume description.
- Replace SECRET_KEY and move DB credentials to environment variables for production.
