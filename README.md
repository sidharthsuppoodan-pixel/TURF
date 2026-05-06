# Turf Booking System

A role-based turf slot booking system built with Django and MySQL.

## Project Link
Access the application here: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## MySQL Setup Guidelines

To run this project with MySQL, follow these steps:

1. **Install MySQL Connector**:
   Ensure you have the `mysqlclient` package installed:
   ```bash
   pip install mysqlclient
   ```

2. **Create Database**:
   Log into your MySQL terminal and create the database:
   ```sql
   CREATE DATABASE turf_db;
   ```

3. **Configure Settings**:
   The `settings.py` is configured with default credentials. Update the `USER` and `PASSWORD` in `turf_project/settings.py` if they differ from your local setup:
   ```python
   'USER': 'root',
   'PASSWORD': 'your_mysql_password',
   ```

4. **Run Migrations**:
   Create the necessary tables in your MySQL database:
   ```bash
   python manage.py migrate
   ```

5. **Start the Server**:
   ```bash
   python manage.py runserver
   ```

## Features
- **Admin**: Full control over turfs and bookings.
- **Manager**: Manage specific turfs and their slots.
- **Customer**: Book and cancel personal slots.
- **Cancellation**: Users and managers can cancel bookings from their dashboards.
