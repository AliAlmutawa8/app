from flask import Blueprint, render_template, request, redirect, url_for, flash
from helpers import current_user, require_login, require_hr
from models import db, CertificationTemplate, CertificationRequest, Certification
from datetime import datetime

cert_bp = Blueprint("certifications", __name__, url_prefix="/certifications")

@cert_bp.route("/new", methods=["GET", "POST"])
@require_login
@require_hr
def new_certification():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        issuer = request.form.get("issuer", "").strip() or None
        questions_raw = request.form.get("questions", "").strip()
        questions = [q.strip() for q in questions_raw.split("\n") if q.strip()]

        if not name:
            flash("Certification name required", "danger")
            return redirect(url_for("certifications.new_certification"))

        template = CertificationTemplate(name=name, issuer=issuer, questions=questions)
        db.session.add(template)
        db.session.commit()
        flash("Certification template added successfully", "success")
        return redirect(url_for("certifications.list_certifications"))

    return render_template("cert_new.html")

@cert_bp.route("/")
@require_login
def list_certifications():
    templates = CertificationTemplate.query.order_by(CertificationTemplate.name).all()
    return render_template("cert_list.html", templates=templates)

@cert_bp.route("/request/<int:template_id>", methods=["GET", "POST"])
@require_login
def request_cert(template_id):
    user = current_user()
    if user.role != "employee":
        flash("Only employees can request certifications", "danger")
        return redirect(url_for("certifications.list_certifications"))

    template = CertificationTemplate.query.get_or_404(template_id)
    questions = template.questions

    if request.method == "POST":
        employee_name = request.form.get("employee_name", "").strip()
        completion_date_str = request.form.get("completion_date")
        
        if not employee_name:
            flash("Please enter your name", "danger")
            return redirect(request.url)
            
        try:
            completion_date = datetime.strptime(completion_date_str, "%Y-%m-%d").date()
        except:
            flash("Invalid date format", "danger")
            return redirect(request.url)

        answers = {"Employee Name": employee_name}
        for i, q in enumerate(questions):
            answer = request.form.get(f"q_{i}", "").strip()
            if not answer:
                flash(f"Please answer all questions", "danger")
                return redirect(request.url)
            answers[q] = answer

        cert_request = CertificationRequest(
            employee_id=user.id,
            cert_template_id=template.id,
            requested_date=completion_date,
            answers=answers,
            status="pending"
        )
        db.session.add(cert_request)
        db.session.commit()
        flash("Certification request submitted successfully", "success")
        return redirect(url_for("certifications.my_requests"))

    return render_template("cert_request.html", template=template, questions=questions)

@cert_bp.route("/my-requests")
@require_login
def my_requests():
    user = current_user()
    if user.role != "employee":
        flash("Access denied", "danger")
        return redirect(url_for("main.index"))
    
    reqs = CertificationRequest.query.filter_by(employee_id=user.id).order_by(CertificationRequest.created_at.desc()).all()
    return render_template("cert_my_requests.html", reqs=reqs)

@cert_bp.route("/requests")
@require_login
@require_hr
def review_requests():
    reqs = CertificationRequest.query.order_by(CertificationRequest.created_at.desc()).all()
    return render_template("cert_review.html", reqs=reqs)

@cert_bp.route("/approve/<int:req_id>")
@require_login
@require_hr
def approve(req_id):
    r = CertificationRequest.query.get_or_404(req_id)
    if r.status != "pending":
        flash("Request already processed", "warning")
        return redirect(url_for("certifications.review_requests"))

    cert = Certification(
        employee_id=r.employee_id,
        name=r.cert_template.name,
        issuer=r.cert_template.issuer,
        issue_date=r.requested_date,
        notes=str(r.answers)
    )
    db.session.add(cert)
    r.status = "approved"
    db.session.commit()
    flash("Request approved successfully", "success")
    return redirect(url_for("certifications.review_requests"))

@cert_bp.route("/reject/<int:req_id>")
@require_login
@require_hr
def reject(req_id):
    r = CertificationRequest.query.get_or_404(req_id)
    if r.status == "pending":
        r.status = "rejected"
        db.session.commit()
        flash("Request rejected", "info")
    else:
        flash("Request already processed", "warning")
    return redirect(url_for("certifications.review_requests"))

