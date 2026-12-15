# StepZone Dance Academy

Original Django diploma project, updated with a simple responsive public website and a separate administrator portal. HTML, CSS, Python, Django and SQLite are retained. Original student model and migrations are preserved.

## 📸 Website Screenshots

### Homepage
![Homepage](screenshots/szhomepage.png)

### About Us
![Registration](screenshots/szregistrationpage.png)

### Dance Classes
![Mobile View](screenshots/szmobview.png)

### Contact Us
![Admin Login](screenshots/szadmindashboard.png)

<p align="center">
  <img src="screenshots/szhomepage.png" width="48%">
  <img src="screenshots/szregistrationpage.png" width="48%">
</p>
<p align="center">
  <img src="screenshots/szmobview.png" width="48%">
  <img src="screenshots/szadmindashboard.png" width="48%">
</p>


## Run locally (Windows PowerShell)

Use Python 3.10 or newer, preferably 3.12 or 3.13. From the folder containing manage.py:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py check
python manage.py test
python manage.py runserver
```

Open http://127.0.0.1:8000/. Public pages do not require login. The small Admin login link in the footer opens /manage_students/. Enter the username and password created with createsuperuser. The portal supports student search/edit/delete, pricing and offers, academy contact details, coach add/edit/delete, password change and logout. Only active superusers who are staff can access the portal. No fixed password is provided.

The new migration copies the original published coach details, address, email and pricing text into editable database records. Verify or replace these example-looking details before publishing. The old About page said founded in 2024 and over a decade of activity; only the stated founding year is retained. Original photos and six dance styles are retained. No student database or Git history is included for privacy. To keep existing local records, back up your old database and copy it into this project locally before migrate, never into GitHub. Old custom-password sessions no longer grant access. Rotate the formerly exposed password anywhere it was reused.

## Production considerations

Local SQLite is suitable for development. Before deployment, configure persistent database storage (e.g. PostgreSQL), production static serving, HTTPS, login rate limiting, backups, and student privacy/retention policies. These hosting-specific steps are not configured here. Set DJANGO_DEBUG=0, DJANGO_SECRET_KEY to a unique generated secret, DJANGO_ALLOWED_HOSTS to your actual hostname(s), and DJANGO_CSRF_TRUSTED_ORIGINS to your actual HTTPS origins if needed. Configure trusted proxy HTTPS handling only according to the host documentation. Local debug uses a temporary generated key, so sessions can expire on process restart; set DJANGO_SECRET_KEY locally for stable sessions. Do not commit secrets, database files or the virtual environment. The old public GitHub ZIP may still expose historical credentials: remove it and address Git history separately.

## Verification

Python syntax and ZIP integrity checked in the editing environment. Django dependencies were unavailable there, so the runtime, migration, security tests and actual browser layout remain to be verified locally using the commands above.
