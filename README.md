# 🏥 Patient Management API

A **Django REST Framework (DRF)** based project to manage patients, doctors, and appointments.  
It includes JWT authentication, separate user roles (patient/doctor), and appointment scheduling with real-world structure and logic.

---

## ⚙️ Features

- User Registration & JWT Login (Accounts App)  
- Patient Profiles (Patients App)  
- Doctor Profiles & Availability (Doctors App)  
- Appointment Booking & Management (Appointments App)  
- Role-based Access Control  
- JSON-based API responses (ready for Postman testing)

---

## 🧩 Project Structure

```
patient_management/
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── patients/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── doctors/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── appointments/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── settings.py
├── urls.py
└── manage.py
```

---

## 🛠️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/patient-management-drf.git
cd patient-management-drf
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate     # Linux / Mac
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser
```bash
python manage.py createsuperuser
```

### 6️⃣ Run Server
```bash
python manage.py runserver
```

---

## 🔑 JWT Authentication Setup

Install **SimpleJWT**:
```bash
pip install djangorestframework-simplejwt
```

Add this to `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}
```

Add URLs in `accounts/urls.py`:

```python
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
```

---

## 📡 API Endpoints Summary

| App | Endpoint | Method | Purpose |
|-----|-----------|--------|----------|
| Accounts | `/api/accounts/register/` | POST | Register new user |
| Accounts | `/api/accounts/token/` | POST | Login user (JWT) |
| Accounts | `/api/accounts/token/refresh/` | POST | Refresh token |
| Patients | `/api/patients/create/` | POST | Create patient profile |
| Patients | `/api/patients/profile/` | GET | Get patient profile |
| Doctors | `/api/doctors/create/` | POST | Create doctor profile |
| Doctors | `/api/doctors/list/` | GET | List all doctors |
| Appointments | `/api/appointments/create/` | POST | Book appointment |
| Appointments | `/api/appointments/my-appointments/` | GET | Get my appointments |
| Appointments | `/api/appointments/update/<id>/` | PATCH | Update appointment status |

---

## 🧾 Example Postman JSONs

### 🔐 Register User
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "StrongPass123"
}
```

### 🔑 Login (JWT)
```json
{
  "username": "john_doe",
  "password": "StrongPass123"
}
```

### 🧍 Create Patient Profile
```json
{
  "age": 29,
  "gender": "Male",
  "phone": "03001234567",
  "address": "Lahore, Pakistan",
  "blood_group": "A+"
}
```

### 🩺 Create Doctor Profile
```json
{
  "specialization": "Cardiologist",
  "experience_years": 8,
  "clinic_address": "Shaukat Khanum Hospital",
  "available_days": ["Monday", "Wednesday", "Friday"],
  "available_time": "10:00 AM - 3:00 PM"
}
```

### 📅 Create Appointment
```json
{
  "doctor": 2,
  "appointment_date": "2025-10-21T10:30:00Z",
  "reason": "Chest pain and shortness of breath"
}
```

### ✅ Update Appointment
```json
{
  "status": "confirmed"
}
```

---

## 🧠 Future Improvements

- Medical Records App (prescriptions, lab reports, etc.)  
- Notifications for appointment confirmations  
- Admin dashboard for data insights  
- Payment integration for online consultations

---

## 🧑‍💻 Author
**Zain Choudry (enigmatix)**  
Django REST Framework Developer | Logic Builder | API Architect