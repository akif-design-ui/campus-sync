
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from database import get_connection

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        connection = get_connection()
        user = connection.execute(
            """
            SELECT id, name, username, password, role, active
            FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()
        connection.close()

        if user and user["active"] and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect(url_for("admin.dashboard"))
            if user["role"] == "teacher":
                return redirect(url_for("teacher.dashboard"))
            if user["role"] == "student":
                return redirect(url_for("student.dashboard"))

            session.clear()
            flash("Invalid account role.", "danger")
        else:
            flash("Invalid username or password.", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped_view


def role_required(*allowed_roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped_view(*args, **kwargs):
            if session.get("role") not in allowed_roles:
                flash("You are not authorized to access this page.", "danger")
                return redirect(url_for("auth.login"))
            return view(*args, **kwargs)

        return wrapped_view

    return decorator
