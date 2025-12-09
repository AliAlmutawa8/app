from flask import session, redirect, url_for, flash
from functools import wraps
from models import User

def current_user():
    """Get the current logged-in user"""
    uid = session.get("user_id")
    if not uid:
        return None
    return User.query.get(uid)

def login_user(user):
    """Log in a user by storing their ID in the session"""
    session["user_id"] = user.id

def logout_user():
    """Log out the current user"""
    session.pop("user_id", None)

def require_login(func):
    """Decorator to require user to be logged in"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user():
            flash("Please log in to access this page", "warning")
            return redirect(url_for("auth.login"))
        return func(*args, **kwargs)
    return wrapper

def require_hr(func):
    """Decorator to require user to have HR role"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        user = current_user()
        if not user or user.role != "hr":
            flash("Access denied. HR privileges required.", "danger")
            return redirect(url_for("main.index"))
        return func(*args, **kwargs)
    return wrapper