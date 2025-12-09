from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, User

employees_bp = Blueprint("employees", __name__, url_prefix="/employees")

@employees_bp.route("/")
@login_required
def list_employees():
    if current_user.role != "hr":
        flash("Access denied. HR privileges required.", "danger")
        return redirect(url_for("main.index"))
        
    employees = User.query.filter_by(role="employee").all()
    return render_template("employees.html", employees=employees)

@employees_bp.route("/new", methods=["GET", "POST"])
@login_required
def add_employee():
    if current_user.role != "hr":
        flash("Access denied. HR privileges required.", "danger")
        return redirect(url_for("main.index"))
        
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        
        if not email or not password:
            flash("Email and password are required", "danger")
            return redirect(url_for("employees.add_employee"))
        
        # Check if user already exists
        existing = User.query.filter_by(email=email).first()
        if existing:
            flash("User with this email already exists", "danger")
            return redirect(url_for("employees.add_employee"))
        
        user = User(email=email, role="employee")
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash("Employee added successfully", "success")
        return redirect(url_for("employees.list_employees"))
    return render_template("employee_new.html")

@employees_bp.route("/<int:employee_id>")
@login_required
def view_employee(employee_id):
    if current_user.role != "hr":
        flash("Access denied. HR privileges required.", "danger")
        return redirect(url_for("main.index"))
        
    employee = User.query.get_or_404(employee_id)
    if employee.role != "employee":
        flash("Invalid employee ID", "danger")
        return redirect(url_for("employees.list_employees"))
    return render_template("employee_detail.html", employee=employee)