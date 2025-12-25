# DaktarKhuji - Telemedicine & Appointment Booking System

DaktarKhuji is a comprehensive telemedicine platform designed to bridge the gap between patients and healthcare providers. It features a robust backend for managing doctor schedules and appointments, coupled with a responsive frontend for seamless user interaction.

## Features

*   **Doctor Directory**: Browse a list of available specialists.
*   **Real-time Availability**: See up-to-date availability status for each doctor.
*   **Appointment Booking**: Easy-to-use booking system for patients.
*   **REST API**: Fully documented API for external integrations.

## Tech Stack

*   **Backend**: Django, Django REST Framework
*   **Frontend**: React, Vite
*   **Database**: SQLite (Development), PostgreSQL (Production ready)

## Installation

### Backend

```bash
cd daktar_project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

*   `GET /api/daktars/` - List all doctors.
*   `POST /api/book/` - Book an appointment.

## License

MIT
