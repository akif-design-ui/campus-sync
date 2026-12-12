
from flask import Blueprint, render_template
from auth import role_required
from database import get_connection

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@role_required("admin")
def dashboard():
    connection = get_connection()

    total_students = connection.execute(
        "SELECT COUNT(*) FROM users WHERE role = 'student' AND active = 1"
    ).fetchone()[0]

    total_teachers = connection.execute(
        "SELECT COUNT(*) FROM users WHERE role = 'teacher' AND active = 1"
    ).fetchone()[0]

    total_subjects = connection.execute(
        "SELECT COUNT(*) FROM subjects"
    ).fetchone()[0]

    pending_results = connection.execute(
        "SELECT COUNT(*) FROM marks WHERE status = 'Pending'"
    ).fetchone()[0]

    recent_students = connection.execute(
        """
        SELECT name, usn, branch, semester
        FROM users
        WHERE role = 'student' AND active = 1
        ORDER BY id DESC
        LIMIT 5
        """
    ).fetchall()

    recent_events = connection.execute(
        """
        SELECT title, description, event_date
        FROM events
        ORDER BY id DESC
        LIMIT 5
        """
    ).fetchall()

    connection.close()

    return render_template(
        "admin_dashboard.html",
        total_students=total_students,
        total_teachers=total_teachers,
        total_subjects=total_subjects,
        pending_results=pending_results,
        recent_students=recent_students,
        recent_events=recent_events
    )
 