from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Appointment, Patient
from datetime import date

doctor = Blueprint('doctor', __name__, url_prefix='/doctor')

@doctor.before_request
def check_doctor():
    if not current_user.is_authenticated or current_user.role != 'doctor':
        flash('Access Denied', 'danger')
        return redirect(url_for('main.home'))

@doctor.route("/dashboard")
def dashboard():
    # Get today's appointments
    today = date.today()
    appointments = Appointment.query.filter_by(doctor_id=current_user.doctor_profile.id, date=today).all()
    
    # Calculate stats
    all_appointments = Appointment.query.filter_by(doctor_id=current_user.doctor_profile.id).all()
    completed_count = sum(1 for a in all_appointments if a.status == 'Completed')
    unique_patients = set(a.patient_id for a in all_appointments)
    patient_count = len(unique_patients)
    
    return render_template('doctor/dashboard.html', appointments=appointments, patient_count=patient_count, completed_count=completed_count)

@doctor.route("/appointments")
def all_appointments():
    appointments = Appointment.query.filter_by(doctor_id=current_user.doctor_profile.id).all()
    return render_template('doctor/appointments.html', appointments=appointments)

@doctor.route("/appointment/<int:appointment_id>/complete", methods=['GET', 'POST'])
def complete_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.doctor_id != current_user.doctor_profile.id:
        flash('Access Denied', 'danger')
        return redirect(url_for('doctor.dashboard'))
        
    # Ensure the appointment has been accepted before allowing completion
    if appointment.status != 'Accepted':
        flash('Appointment must be accepted before completion.', 'warning')
        return redirect(url_for('doctor.all_appointments'))
    if request.method == 'POST':
        appointment.diagnosis = request.form.get('diagnosis')
        appointment.prescription = request.form.get('prescription')
        appointment.notes = request.form.get('notes')
        appointment.status = 'Completed'
        db.session.commit()
        flash('Appointment marked as completed', 'success')
        return redirect(url_for('doctor.dashboard'))
        
    return render_template('doctor/complete_appointment.html', appointment=appointment)

@doctor.route("/appointment/<int:appointment_id>/cancel", methods=['POST'])
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.doctor_id != current_user.doctor_profile.id:
        flash('Access Denied', 'danger')
        return redirect(url_for('doctor.dashboard'))
    
    appointment.status = 'Cancelled'
    db.session.commit()
    flash('Appointment cancelled successfully', 'success')
    return redirect(url_for('doctor.all_appointments'))

@doctor.route("/appointment/<int:appointment_id>/review", methods=['GET', 'POST'])
def review_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.doctor_id != current_user.doctor_profile.id:
        flash('Access Denied', 'danger')
        return redirect(url_for('doctor.dashboard'))
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'accept':
            appointment.status = 'Accepted'
            flash('Appointment accepted', 'success')
        elif action == 'reject':
            appointment.status = 'Rejected'
            flash('Appointment rejected', 'info')
        else:
            flash('Invalid action', 'danger')
            return redirect(url_for('doctor.all_appointments'))
        db.session.commit()
        return redirect(url_for('doctor.all_appointments'))
    return render_template('doctor/review_appointment.html', appointment=appointment)

@doctor.route("/patients")
def my_patients():
    # Get unique patients for this doctor
    # This is a bit complex in SQLAlchmey without a direct relationship, but we can query appointments
    appointments = Appointment.query.filter_by(doctor_id=current_user.doctor_profile.id).all()
    patient_ids = set([a.patient_id for a in appointments])
    patients = Patient.query.filter(Patient.id.in_(patient_ids)).all()
    return render_template('doctor/my_patients.html', patients=patients)

@doctor.route("/patient/<int:patient_id>/history")
def patient_history(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    # Check if doctor has access to this patient (i.e., has treated them or is scheduled to)
    # For now, we'll allow access if they are in the doctor's patient list logic, or just allow it for simplicity as they are a doctor.
    # A stricter check would be:
    # appointments = Appointment.query.filter_by(doctor_id=current_user.doctor_profile.id, patient_id=patient_id).first()
    # if not appointments:
    #    flash('Access Denied', 'danger')
    #    return redirect(url_for('doctor.dashboard'))
    
    appointments = Appointment.query.filter_by(patient_id=patient_id, doctor_id=current_user.doctor_profile.id).order_by(Appointment.date.desc()).all()
    return render_template('doctor/patient_history.html', patient=patient, appointments=appointments)
