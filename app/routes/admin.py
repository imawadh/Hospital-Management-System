from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db, bcrypt
from app.models import User, Doctor, Patient, Appointment, Department

admin = Blueprint('admin', __name__, url_prefix='/admin')

@admin.before_request
def check_admin():
    if not current_user.is_authenticated or current_user.role != 'admin':
        flash('Access Denied', 'danger')
        return redirect(url_for('main.home'))

@admin.route("/dashboard")
def dashboard():
    doctor_count = Doctor.query.count()
    patient_count = Patient.query.count()
    appointment_count = Appointment.query.count()
    return render_template('admin/dashboard.html', doctor_count=doctor_count, patient_count=patient_count, appointment_count=appointment_count)

@admin.route("/doctors")
def manage_doctors():
    doctors = Doctor.query.all()
    return render_template('admin/manage_doctors.html', doctors=doctors)

@admin.route("/doctors/add", methods=['GET', 'POST'])
def add_doctor():
    departments = Department.query.all()
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        department_id = request.form.get('department')
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(username=username, email=email, password=hashed_password, role='doctor')
        db.session.add(user)
        db.session.commit()
        
        doctor = Doctor(user_id=user.id, department_id=department_id)
        db.session.add(doctor)
        db.session.commit()
        
        flash('Doctor added successfully', 'success')
        return redirect(url_for('admin.manage_doctors'))
        
    return render_template('admin/add_doctor.html', departments=departments)

@admin.route("/patients")
def manage_patients():
    patients = Patient.query.all()
    return render_template('admin/manage_patients.html', patients=patients)


@admin.route("/appointment/<int:appointment_id>/cancel", methods=['POST'])
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    # Admin can cancel any appointment regardless of current status
    if appointment.status == 'Cancelled':
        flash('Appointment is already cancelled.', 'info')
        return redirect(url_for('admin.view_appointments'))
    appointment.status = 'Cancelled'
    db.session.commit()
    flash('Appointment cancelled successfully.', 'success')
    return redirect(url_for('admin.view_appointments'))



@admin.route("/doctor/<int:doctor_id>/delete")
def delete_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    # Delete user account associated with doctor
    user = User.query.get(doctor.user_id)
    
    # Manually delete appointments first if cascade is not set up correctly in models
    appointments = Appointment.query.filter_by(doctor_id=doctor.id).all()
    for appt in appointments:
        db.session.delete(appt)
        
    db.session.delete(doctor)
    if user:
        db.session.delete(user)
        
    db.session.commit()
    flash('Doctor deleted successfully', 'success')
    return redirect(url_for('admin.manage_doctors'))

@admin.route("/doctor/<int:doctor_id>/edit", methods=['GET', 'POST'])
def edit_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    departments = Department.query.all()
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        department_id = request.form.get('department')
        
        # Update user details
        user = User.query.get(doctor.user_id)
        user.username = username
        user.email = email
        
        # Update doctor details
        doctor.department_id = department_id
        
        db.session.commit()
        flash('Doctor updated successfully', 'success')
        return redirect(url_for('admin.manage_doctors'))
        
    return render_template('admin/edit_doctor.html', doctor=doctor, departments=departments)

@admin.route("/appointments")
def view_appointments():
    appointments = Appointment.query.all()
    return render_template('admin/view_appointments.html', appointments=appointments)


@admin.route("/patient/<int:patient_id>/delete")
def delete_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    user = User.query.get(patient.user_id)
    db.session.delete(user)
    db.session.commit()
    flash('Patient deleted successfully', 'success')
    return redirect(url_for('admin.manage_patients'))
