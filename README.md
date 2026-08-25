# DaktarKhuji (Telemedicine & Booking System)

DaktarKhuji is a full-stack telemedicine platform designed to bridge the gap between patients and healthcare providers. Built with a Django REST Framework backend and a React frontend, it features a robust scheduling and appointment booking system.

## 🎯 Purpose
To demonstrate practical full-stack CRUD operations, relational database constraints (Doctor/Patient/Appointment mapping), and robust REST API design using Django.

## 📸 Architecture & Workflow

```mermaid
flowchart TD
    subgraph Client [React Frontend]
        List["DaktarTalika (Doctor Directory)"]
        Form["KagojPatra (Booking Form)"]
    end
    
    subgraph Server [Django REST API]
        RouterList["GET /api/daktars/"]
        RouterBook["POST /api/book/"]
    end
    
    subgraph Database [PostgreSQL / SQLite]
        ModelDoc["Ustad (Doctor)"]
        ModelPat["Bechara (Patient)"]
        ModelAppt["Milone (Appointment)"]
    end
    
    List <-->|"Fetch Available Doctors"| RouterList
    RouterList <-->|"Query"| ModelDoc
    Form -->|"Submit Appointment Data"| RouterBook
    RouterBook -->|"get_or_create"| ModelPat
    RouterBook -->|"Link ForeignKeys"| ModelAppt
```

## ✨ Features

- **Real-Time Doctor Directory**: Patients can browse a list of available specialists (`Ustad`). The backend uses inverted logic (`if not faka_ache == False`) to filter for currently available practitioners.
- **Dynamic Patient Registration**: The booking endpoint automatically creates new patient records (`Bechara`) on the fly if they don't already exist, streamlining the UX.
- **Relational Booking Engine**: Appointments (`Milone`) securely link the Doctor and Patient using `ForeignKey` relationships, ensuring data integrity.
- **Modern React Interface**: A clean, responsive frontend built with Vite and React that consumes the Django APIs.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `Ustad` for Doctor, `Bechara` for Patient, `Milone` for Appointment) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## 🔌 API Endpoints

| Method | Endpoint | Description | Payload Example |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/daktars/` | List all available doctors | N/A |
| `POST` | `/api/book/` | Book a new appointment | `{ "patient_name": "Rahim", "doctor_id": 1, "time": "2024-12-01T10:00:00Z" }` |

## ⚙️ Setup & Installation

### Backend

```bash
cd daktar_project
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python populate_data.py # Optional: Add sample doctors
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Navigate to `http://localhost:5173` to access the portal.

## 📜 License
MIT License
