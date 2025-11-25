from app import create_app, db, bcrypt
from app.models import User, Department
import os

app = create_app()

def setup_database(app):
    with app.app_context():
        db.create_all()
        
        # Create Admin if not exists
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            hashed_password = bcrypt.generate_password_hash('admin123').decode('utf-8')
            admin = User(username='admin', email='admin@hospital.com', password=hashed_password, role='admin')
            db.session.add(admin)
            db.session.commit()
            print("Admin user created.")
        
        # Create initial departments if not exist
        if not Department.query.first():
            depts = ['Cardiology', 'Neurology', 'Orthopedics', 'Pediatrics', 'General Medicine']
            for d_name in depts:
                dept = Department(name=d_name, description=f'Department of {d_name}')
                db.session.add(dept)
            db.session.commit()
            print("Initial departments created.")

if __name__ == '__main__':
    if not os.path.exists('site.db'):
        setup_database(app)
    else:
        # Check if tables exist, if not create them (e.g. if db file exists but is empty)
        setup_database(app)
        
    app.run(debug=True)
