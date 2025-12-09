from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user as flask_login_user, logout_user as flask_logout_user
from models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            flask_login_user(user)
            flash("Logged in successfully", "success")
            return redirect(url_for("main.index"))
        else:
            flash("Invalid credentials", "danger")
    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    flask_logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for("auth.login"))