# CampusSync — Smart Campus Management Portal

CampusSync is a role-based campus administration and academic tracking web application built with **Python (Flask)** and **SQLite**. Designed to streamline college workflows, it connects Administrators, Teachers, and Students on a single platform with features like offline voice-command mark entry, CSV bulk onboarding, digital leave approvals, and automated PDF grade card generation.

---

## Key Features

### Role-Based Dashboards
* **Administrator Portal:** Manage student records (USN-based), assign subjects to faculty, publish campus events/notifications, and onboard entire batches at once via **CSV bulk upload**.
* **Teacher Portal:** Update student attendance and internal/exam marks, review and approve/reject student leave requests, and enter student marks hands-free using **offline voice commands**.
* **Student Portal:** View real-time attendance percentages, subject-wise marks, campus announcements, submit online leave permission requests, and download official **PDF Grade Cards**.

### Standout Capabilities
* **Offline Voice-Command Mark Entry:** Powered by **Vosk** speech recognition, allowing faculty to dictate student USNs and marks locally without relying on cloud speech APIs or internet connectivity.
* **Automated PDF Grade Cards:** Generates clean, downloadable academic transcripts on the fly using **ReportLab**.
* **Bulk Student Onboarding:** Upload a `.csv` file to populate student databases instantly instead of manual entry.

---

## Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite3
* **Frontend:** HTML5, CSS3, JavaScript, Jinja2 Templates
* **Voice Recognition:** Vosk (Offline Speech-to-Text) + PyAudio / SoundDevice
* **PDF Generation:** ReportLab

---

## Project Structure

```text
CampusSync/
├── app.py                  # Main Flask application, routes, & database logic
├── campus.db               # SQLite database (auto-generated on first run)
├── requirements.txt        # Python dependencies
├── model/                  # Vosk offline speech recognition model directory
├── static/
│   └── style.css           # Custom UI styling
└── templates/
    ├── base.html           # Shared layout template
    ├── login.html          # Role-based authentication page
    ├── admin_dashboard.html
    ├── teacher_dashboard.html
    └── student_dashboard.html
