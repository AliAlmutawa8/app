from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import User, Certification

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
@login_required
def index():
    if current_user.role == "hr":
        employees = User.query.filter_by(role="employee").all()
        return render_template("home.html", employees=employees)
    else:
        certs = Certification.query.filter_by(employee_id=current_user.id).all()
        return render_template("home.html", certifications=certs)
