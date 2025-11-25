# 🏥 Hospital Management System

A modern, full-featured Hospital Management System built with Flask and Tailwind CSS. This system streamlines hospital operations with role-based access for Admins, Doctors, and Patients.

![Flask](https://img.shields.io/badge/Flask-2.3.0-green?style=flat-square&logo=flask)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.0-38B2AC?style=flat-square&logo=tailwind-css)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## ✨ Features

### 👤 Role-Based Access Control
- **Admin Dashboard**: Manage doctors, view all appointments, add departments
- **Doctor Dashboard**: Accept/reject appointments, complete consultations, view patient history
- **Patient Dashboard**: Book appointments, view medical history, attend consultations

### 🎯 Key Functionality
- ✅ User authentication and authorization
- ✅ Appointment workflow (Pending → Accepted → Completed/Rejected)
- ✅ Department management
- ✅ Doctor profile management (Add, Edit, Delete)
- ✅ Patient medical history tracking
- ✅ Real-time statistics and analytics
- ✅ Secure password hashing
- ✅ Session management
- ✅ Flash messaging system

### 🎨 Modern UI/UX
- 🌟 Stunning glassmorphism design
- 🎭 Animated gradient backgrounds with blob effects
- 📱 Fully responsive layouts
- ✨ Smooth transitions and hover effects
- 🎨 Professional color schemes
- 🔔 Interactive flash messages

---

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM for database operations
- **Flask-Login** - User session management
- **Flask-Bcrypt** - Password hashing
- **SQLite** - Database

### Frontend
- **HTML5** - Structure
- **Tailwind CSS** - Utility-first CSS framework
- **Jinja2** - Template engine
- **Custom CSS** - Animations and effects

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for cloning)

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`

---

## 📦 Dependencies

Create a `requirements.txt` file with:
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.3
Flask-Login==0.6.2
Flask-Bcrypt==1.0.1
```

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 🗂️ Project Structure

```
Hospital Management System/
│
├── app/
│   ├── __init__.py           # Application factory
│   ├── models.py             # Database models
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── main.py           # Main routes
│   │   ├── auth.py           # Authentication routes
│   │   ├── admin.py          # Admin routes
│   │   ├── doctor.py         # Doctor routes
│   │   └── patient.py        # Patient routes
│   │
│   └── templates/
│       ├── base.html         # Base template
│       ├── home.html         # Landing page
│       │
│       ├── auth/             # Authentication templates
│       │   ├── login.html
│       │   └── register.html
│       │
│       ├── admin/            # Admin templates
│       │   ├── dashboard.html
│       │   ├── add_doctor.html
│       │   ├── manage_doctors.html
│       │   └── view_appointments.html
│       │
│       ├── doctor/           # Doctor templates
│       │   ├── dashboard.html
│       │   ├── appointments.html
│       │   ├── complete_appointment.html
│       │   ├── my_patients.html
│       │   └── patient_history.html
│       │
│       └── patient/          # Patient templates
│           ├── dashboard.html
│           ├── department.html
│           ├── history.html
│           └── attend_appointment.html
│
├── instance/
│   └── site.db               # SQLite database (auto-generated)
│
├── run.py                    # Application entry point
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## 👥 User Roles & Permissions

### 🔐 Admin
**Default Credentials:**
- Username: `admin`
- Password: `admin123`

**Capabilities:**
- Add, edit, and delete doctors
- View all appointments across the system
- Manage departments
- Access system-wide statistics

### 👨‍⚕️ Doctor
**Registration:** Admins create doctor accounts

**Capabilities:**
- View assigned appointments
- Accept or reject appointment requests
- Complete appointments with diagnosis and prescriptions
- View patient medical history (restricted to own patients)
- Access personal dashboard with statistics

### 🧑‍🦱 Patient
**Registration:** Self-registration available

**Capabilities:**
- Browse doctors by department
- Book appointments with doctors
- View appointment history
- View medical records (diagnosis, prescriptions)
- Attend accepted appointments

---

## 📊 Database Schema

### Models

#### User
- `id` (Primary Key)
- `username` (Unique)
- `email` (Unique)
- `password` (Hashed)
- `role` (admin, doctor, patient)

#### DoctorProfile
- `id` (Primary Key)
- `user_id` (Foreign Key → User)
- `department_id` (Foreign Key → Department)

#### PatientProfile
- `id` (Primary Key)
- `user_id` (Foreign Key → User)

#### Department
- `id` (Primary Key)
- `name` (Unique)

#### Appointment
- `id` (Primary Key)
- `patient_id` (Foreign Key → PatientProfile)
- `doctor_id` (Foreign Key → DoctorProfile)
- `date`
- `time`
- `status` (Pending, Accepted, Rejected, Completed, Cancelled)
- `diagnosis`
- `prescription`
- `notes`

---

## 🎯 Usage Guide

### Getting Started

1. **First Time Setup:**
   - Run the application
   - Database tables are created automatically
   - Admin user is created with default credentials

2. **Admin Workflow:**
   - Login as admin
   - Add departments (if not already present)
   - Add doctors to various departments
   - Monitor appointments and system activity

3. **Doctor Workflow:**
   - Login with credentials provided by admin
   - Review pending appointments
   - Accept/reject appointment requests
   - Complete consultations with diagnosis and prescriptions
   - View patient history

4. **Patient Workflow:**
   - Register a new account
   - Login to the system
   - Browse available departments and doctors
   - Book an appointment
   - Wait for doctor approval
   - Attend appointment once accepted
   - View medical history and records

---

## 🔒 Security Features

- ✅ Password hashing using Bcrypt
- ✅ CSRF protection on all forms
- ✅ SQL injection prevention via ORM
- ✅ Session-based authentication
- ✅ Role-based access control
- ✅ Login required decorators
- ✅ Input validation

---

## 🎨 UI Features

### Design Elements
- **Glassmorphism Effect:** Modern glass-like navigation and cards
- **Animated Backgrounds:** Smooth blob animations with gradient colors
- **Responsive Design:** Works perfectly on desktop, tablet, and mobile
- **Micro-interactions:** Hover effects, scale transforms, and transitions
- **Typography:** 'Plus Jakarta Sans' for a modern, professional look
- **Color Palette:** Blue/Indigo primary colors with accent colors

### Animations
- Blob background animations (10s infinite loop)
- Fade-in-down flash messages
- Hover lift effects on buttons and cards
- Scale transformations on interactive elements

---

## 🧪 Testing

### Reset Database
To start fresh with a clean database:
```bash
# Stop the server (Ctrl+C)
# Delete the database
Remove-Item instance\site.db -Force  # Windows PowerShell
rm instance/site.db                   # macOS/Linux

# Restart the server
python run.py
```

---

## 🚧 Future Enhancements

- [ ] Email notifications for appointments
- [ ] SMS reminders
- [ ] Payment integration
- [ ] Medical report uploads
- [ ] Video consultation feature
- [ ] Multi-language support
- [ ] Advanced search and filtering
- [ ] Export medical records to PDF
- [ ] Prescription printing
- [ ] Analytics dashboard with charts

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- Flask Documentation
- Tailwind CSS
- Font: Plus Jakarta Sans by Google Fonts
- Icons: Heroicons

---

## 📞 Support

If you have any questions or issues, please open an issue on GitHub or contact the maintainer.

---

## 📸 Screenshots

### Home Page
Modern landing page with animated gradient background and glassmorphism effects.

### Patient Dashboard
Clean, intuitive interface for browsing departments and booking appointments.

### Doctor Dashboard
Professional workspace with appointment management and patient history.

### Admin Panel
Comprehensive system management with doctor profiles and appointment oversight.

---

## 🌟 Star History

If you find this project helpful, please consider giving it a ⭐️!

---

**Built with ❤️ using Flask and Tailwind CSS**

**Last Updated:** November 2025
