# Event Registration System
## Project Overview
The Event Registration System is a web-based application developed using Python and Django. It allows students to view available events and register for their preferred events.
## Technologies Used
- Python
- Django
- HTML
- CSS
- SQLite Database
## Features
- Display available events.
- Student event registration.
- Prevent duplicate registrations.
- Manage event seat availability.
- Prevent registration when an event is full.
- Store student registration details.
- Django Admin dashboard for managing events and registrations.
- Registration success confirmation page.
## Project Structure
- `event_registration/` – Main Django project.
- `eventapp/` – Event management application.
- `manage.py` – Django management utility.
- `requirements.txt` – Project dependencies.
## How to Run the Project
1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install dependencies:
   `pip install -r requirements.txt`
5. Apply migrations:
   `python manage.py migrate`
6. Start the development server:
   `python manage.py runserver`
7. Open `http://127.0.0.1:8000/` in your browser.
## Developer
Developed as part of the CodeAlpha Backend Development Internship.
## Project Name
CodeAlpha_Event_Registration