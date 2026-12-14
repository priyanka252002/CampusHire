# Campus Recruitment Management System

## Project Overview
The Campus Recruitment Management System is a Django-based web application designed to simplify and manage campus placement activities.

It provides separate dashboards for Admin, HR, and Students to manage recruitment activities efficiently.

## Key Features

- **User Authentication:** Login and role-based access for Admin, HR, and Students.
- **Student Management:** Add, update, view, and manage student profiles.
- **Company Management:** Manage company details and active/inactive status.
- **Placement Drives:** Create and manage placement drives.
- **Eligibility Checking:** Match student skills and year of passing with drive requirements.
- **Application Management:** Allow students to apply for eligible placement drives.
- **Applicant Tracking:** HR and Admin can view students who applied for drives.
- **Resume Management:** Manage student resumes.
- **Email Notifications:** SMTP-based email functionality.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- MySQL / SQLite (mention the database actually used)
- SMTP

## Project Structure

- `accounts/` – User authentication and account management.
- `company/` – Company and placement drive management.
- `students/` – Student profile and application management.
- `HrMgmtPortal/` – Main Django project configuration.
- `templates/` – HTML templates.
- `static/` – CSS, JavaScript, and static assets.
- `manage.py` – Django management utility.

## Installation and Setup

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate to the project directory:

   `cd HrMgmtPortal`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate the virtual environment:

   Windows:
   `venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Apply migrations:

   `python manage.py migrate`

7. Start the development server:

   `python manage.py runserver`

8. Open the application in your browser:

   `http://127.0.0.1:8000/`

## My Contribution

Developed a role-based recruitment management application using Django, implementing student and company management, placement drive handling, eligibility checking, and application tracking.

## Author

Priyanka Singh