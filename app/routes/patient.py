from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Doctor, Department, Appointment
from datetime import datetime

patient = Blueprint('patient', __name__, url_prefix='/patient')

@patient.before_request
def check_patient():
    if not current_user.is_authenticated or current_user.role != 'patient':
        flash('Access Denied', 'danger')
        return redirect(url_for('main.home'))

@patient.route("/dashboard")
def dashboard():
    departments = Department.query.all()
    return render_template('patient/dashboard.html', departments=departments)

@patient.route("/department/<int:department_id>")
def view_department(department_id):
    department = Department.query.get_or_404(department_id)
    doctors = Doctor.query.filter_by(department_id=department_id).all()
    return render_template('patient/view_department.html', department=department, doctors=doctors)

@patient.route("/book/<int:doctor_id>", methods=['GET', 'POST'])
def book_appointment(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    if request.method == 'POST':
        date_str = request.form.get('date')
        time_str = request.form.get('time')
        
        appt_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        appt_time = datetime.strptime(time_str, '%H:%M').time()
        
        # Check availability (simplified: check if slot is taken)
        existing = Appointment.query.filter_by(doctor_id=doctor_id, date=appt_date, time=appt_time).first()
        if existing:
            flash('Slot already booked. Please choose another time.', 'danger')
            return redirect(url_for('patient.book_appointment', doctor_id=doctor_id))
            
        appointment = Appointment(
            doctor_id=doctor_id,
            patient_id=current_user.patient_profile.id,
            date=appt_date,
            time=appt_time,
            status='Pending'
        )
        db.session.add(appointment)
        db.session.commit()
        flash('Waiting for doctor to accept the appointment.', 'success')
        return redirect(url_for('patient.dashboard'))
        
    return render_template('patient/book_appointment.html', doctor=doctor)

@patient.route("/history")
def history():
    appointments = Appointment.query.filter_by(patient_id=current_user.patient_profile.id).order_by(Appointment.date.desc()).all()
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Doctor, Department, Appointment
from datetime import datetime

patient = Blueprint('patient', __name__, url_prefix='/patient')

@patient.before_request
def check_patient():
    if not current_user.is_authenticated or current_user.role != 'patient':
        flash('Access Denied', 'danger')
        return redirect(url_for('main.home'))

@patient.route("/dashboard")
def dashboard():
    departments = Department.query.all()
    return render_template('patient/dashboard.html', departments=departments)

@patient.route("/department/<int:department_id>")
def view_department(department_id):
    department = Department.query.get_or_404(department_id)
    doctors = Doctor.query.filter_by(department_id=department_id).all()
    return render_template('patient/view_department.html', department=department, doctors=doctors)

@patient.route("/book/<int:doctor_id>", methods=['GET', 'POST'])
def book_appointment(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    if request.method == 'POST':
        date_str = request.form.get('date')
        time_str = request.form.get('time')
        
        appt_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        appt_time = datetime.strptime(time_str, '%H:%M').time()
        
        # Check availability (simplified: check if slot is taken)
        existing = Appointment.query.filter_by(doctor_id=doctor_id, date=appt_date, time=appt_time).first()
        if existing:
            flash('Slot already booked. Please choose another time.', 'danger')
            return redirect(url_for('patient.book_appointment', doctor_id=doctor_id))
            
        appointment = Appointment(
            doctor_id=doctor_id,
            patient_id=current_user.patient_profile.id,
            date=appt_date,
            time=appt_time,
            status='Pending'
        )
        db.session.add(appointment)
        db.session.commit()
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('patient.dashboard'))
        
    return render_template('patient/book_appointment.html', doctor=doctor)

@patient.route("/history")
def history():
    appointments = Appointment.query.filter_by(patient_id=current_user.patient_profile.id).order_by(Appointment.date.desc()).all()
    return render_template('patient/history.html', appointments=appointments)

@patient.route("/appointment/<int:appointment_id>/attend")
def attend_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.patient_id != current_user.patient_profile.id:
        flash('Access Denied', 'danger')
        return redirect(url_for('patient.history'))
        
    if appointment.status != 'Accepted':
        flash('You can only attend appointments that have been accepted by the doctor.', 'warning')
        return redirect(url_for('patient.history'))
        
    return render_template('patient/attend_appointment.html', appointment=appointment)

@patient.route("/appointment/<int:appointment_id>/cancel")
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.patient_id != current_user.patient_profile.id:
        flash('Appointment request submitted, awaiting doctor approval.', 'success')
        return redirect(url_for('patient.dashboard'))
        
    # Allow cancellation while appointment is pending or booked
    if appointment.status == 'Cancelled':
        flash('Appointment is already cancelled.', 'info')
        return redirect(url_for('patient.history'))
        
    appointment.status = 'Cancelled'
    db.session.commit()
    flash('Appointment cancelled successfully', 'success')
    return redirect(url_for('patient.history'))
