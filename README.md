# Campus Event & Club Management System

A Django web application for managing university clubs and events. Students can join clubs, view events, and register for activities. Club managers can create and manage their clubs and events. Admins moderate the platform.

## Features

- **User Roles**: Student, Club Manager, Admin
- **Club Management**: Create, approve, join clubs with logos
- **Event Management**: Create events, manage registration, capacity limits
- **Authentication**: Custom user model with registration/login
- **Authorization**: Role-based access control (RBAC)
- **File Uploads**: Profile pictures and club logos
- **User Profiles**: View and edit user information

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/campus-club-management.git
   cd campus-club-management
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # Activate it
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a .env file** (optional, for settings)
   ```bash
   cp .env.example .env
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```
   Enter username, email, and password when prompted.

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
campus-club-management/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── README.md                # This file
├── config/                  # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # URL routing
│   └── wsgi.py              # Production server config
├── users/                   # User app
│   ├── models.py            # Custom User model
│   ├── views.py             # User views
│   ├── forms.py             # Registration, login forms
│   ├── urls.py              # User URL routes
│   └── templates/
├── clubs/                   # Clubs app
│   ├── models.py            # Club, Membership models
│   ├── views.py             # Club views
│   ├── forms.py             # Club forms
│   ├── urls.py              # Club URL routes
│   └── templates/
├── events/                  # Events app
│   ├── models.py            # Event, EventRegistration models
│   ├── views.py             # Event views
│   ├── forms.py             # Event forms
│   ├── urls.py              # Event URL routes
│   └── templates/
├── static/                  # CSS, JS, images
│   └── css/
│       └── style.css
└── templates/               # Global templates
    ├── base.html            # Base template
    ├── home.html            # Home page
    └── ...
```

## User Roles & Permissions

### Student
- View approved clubs
- Join/leave clubs
- View club events
- Register for events
- View own profile

### Club Manager
- Create clubs (require admin approval)
- Edit own clubs
- Upload club logo
- Create events for own club
- Edit/delete own events
- View event participants
- View club members

### Admin
- Approve/reject clubs
- Delete clubs
- View all users
- Change user roles
- Delete users
- View/delete events
- Full system access

## Running the Application

1. Activate virtual environment
2. Run: `python manage.py runserver`
3. Visit http://127.0.0.1:8000/
4. Admin panel: http://127.0.0.1:8000/admin/

## Creating Test Data

```bash
# Create superuser
python manage.py createsuperuser

# Create regular users and clubs via admin panel or shell
python manage.py shell
```

## Common Commands

```bash
# Create migrations for model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run Django shell
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic
```

## Technologies Used

- **Django 4.2** - Web framework
- **Python 3.8+** - Programming language
- **SQLite** - Database (development)
- **HTML/CSS** - Frontend
- **Bootstrap** - CSS framework

## Requirements Checklist

- [x] Custom User Model
- [x] User Registration & Login
- [x] Role-Based Access Control
- [ ] Club Management
- [ ] Event Management
- [ ] File Uploads
- [ ] Authorization Checks
- [ ] User Profiles
- [ ] Club Approval System
- [ ] Event Registration

## Notes

- Default role for new users: Student
- Clubs must be approved by admin before visibility
- Event registration stops when capacity is reached
- File uploads: Profile pictures and club logos

## Support

For issues or questions, check Django documentation: https://docs.djangoproject.com/

## License

This project is for educational purposes.
