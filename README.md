# JobTrack – Job Application Management System

JobTrack is a web-based Job Application Management System developed using Python and Django. It helps users organize job applications, monitor application progress, and manage interview schedules from a single dashboard.

## Features

- User registration, login, and logout
- Personalized dashboard with application statistics
- Add, view, edit, and delete job applications
- Search applications by company name, job title, and location
- Filter applications by application status
- Quick application status updates
- Schedule and manage interviews
- Interview calendar with monthly, weekly, and list views
- Upcoming interview reminders
- Dashboard analytics using charts
- User-specific data access and authentication
- Responsive interface using Bootstrap

## Screenshots

### Login
![Login](screenshorts/login.png)

### Register
![Register](screenshorts/register.png)

### Dashboard
![Dashboard](screenshorts/dashboard.png)

### My Applications
![My Applications](screenshorts/applications.png)

### Add Job Application
![Add Job Application](screenshorts/add-application.png)

### Application Details
![Application Details](screenshorts/application-details.png)

### My Interviews
![My Interviews](screenshorts/interviews.png)

### Interview Calendar
![Interview Calendar](screenshorts/interview-calendar.png)

### Account Settings
![Account Settings](screenshorts/account-settings.png)

## Technology Stack

**Backend**
- Python
- Django

**Frontend**
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Chart.js
- FullCalendar

**Database**
- SQLite (local development)
- PostgreSQL (production deployment)

**Tools**
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
JobTrack/
│
├── jobtrack/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tracker/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── registration/
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Karan-Nagrale/JobTrack-Django.git
```

### 2. Open the project directory

```bash
cd JobTrack-Django
```

### 3. Create a virtual environment

```bash
python -m venv env
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.\env\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Set a development secret key and configure `DEBUG=True` for local development.

### 7. Apply migrations

```bash
python manage.py migrate
```

### 8. Create a superuser

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Application Modules

### 1. User Authentication
Users can register, log in, and securely access their personal job application data.

### 2. Job Application Management
Users can create, update, delete, search, and filter job applications.

### 3. Interview Management
Users can schedule interviews, manage interview details, and view upcoming interviews.

### 4. Dashboard and Analytics
The dashboard displays application statistics, recent applications, upcoming interviews, and charts showing application progress.

## Testing

Run the Django test suite:

```bash
python manage.py test tracker
```

## Future Improvements

- Email notifications for upcoming interviews
- Resume upload and management
- Job application export to CSV or PDF
- Advanced analytics and reporting
- Job portal API integration

## Author

**Karan Nagrale**

- GitHub: https://github.com/Karan-Nagrale

## License

This project is developed for educational and portfolio purposes.