from extensions import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from sqlalchemy.types import JSON


class User(db.Model, UserMixin):
    """User model for authentication (HR and employees)"""
    __tablename__ = "user"
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(200), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default="employee")  # "hr" or "employee"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    certifications = db.relationship("Certification", backref="user", cascade="all, delete-orphan")
    cert_requests = db.relationship("CertificationRequest", backref="user", cascade="all, delete-orphan")

    def set_password(self, password):
        """Hash and set the user's password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify the user's password"""
        return check_password_hash(self.password_hash, password)

    def get_id(self):
        """Required by Flask-Login"""
        return str(self.id)


class Employee(db.Model):
    """Employee model for tracking employee information (deprecated - using User instead)"""
    __tablename__ = "employee"
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(120), nullable=False)
    last_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Employee {self.first_name} {self.last_name}>"


class CertificationTemplate(db.Model):
    """Template for different types of certifications"""
    __tablename__ = "certification_template"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(250), nullable=False, unique=True)
    issuer = db.Column(db.String(200))
    questions = db.Column(JSON, default=[])  # List of questions employees must answer
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<CertificationTemplate {self.name}>"


class Certification(db.Model):
    """Approved certification assigned to a user"""
    __tablename__ = "certification"
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    name = db.Column(db.String(250), nullable=False)
    issuer = db.Column(db.String(200))
    issue_date = db.Column(db.Date, nullable=False)
    expiry_date = db.Column(db.Date)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Certification {self.name} for User {self.employee_id}>"


class CertificationRequest(db.Model):
    """Employee request for certification approval"""
    __tablename__ = "certification_request"
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    cert_template_id = db.Column(db.Integer, db.ForeignKey("certification_template.id"), nullable=False)
    requested_date = db.Column(db.Date, nullable=False)  # The date they completed the certification
    answers = db.Column(JSON, default={})  # Dictionary of question: answer pairs
    status = db.Column(db.String(20), default="pending")  # "pending", "approved", "rejected"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    cert_template = db.relationship("CertificationTemplate")

    def __repr__(self):
        return f"<CertificationRequest {self.id} - {self.status}>"
