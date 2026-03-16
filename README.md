# Task Manager

## Description

A robust Django-based task management system designed to help users organize, track, and manage their daily activities efficiently.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS

### 🚧 Project Status: Work in Progress (Active)
* **Phase 1:** Models, Views, and UI (Completed ✅)
* **Phase 2:** Building the API using Django REST Framework (Currently working on it ⏳)

## Project Structure

```
task_manger/
├── task_manger/          # Main Django project configuration
│   ├── settings.py       # Project settings
│   ├── urls.py           # URL routing
│   ├── asgi.py           # ASGI configuration
│   └── wsgi.py           # WSGI configuration
├── tasks/                # Django app for task management
│   ├── models.py         # Database models
│   ├── views.py          # View logic
│   ├── urls.py           # App URL routing
│   ├── forms.py          # Django forms
│   ├── admin.py          # Admin configuration
│   ├── templates/        # HTML templates
│   └── migrations/       # Database migrations
├── templates/            # Global templates
├── manage.py             # Django management script
├── db.sqlite3            # SQLite database
└── README.md
```

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mhmedgalal/Task-Manager.git
   cd Task-Manager
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt  # If available
   pip install django  # Or install Django manually
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

The application will be available at `http://127.0.0.1:8000/`

## Usage

- Register a new account or log in with existing credentials
- Create tasks by clicking the **"Add Task"** button
- Edit or delete tasks from the task list view
- Mark tasks as complete when done
- View task details and track progress efficiently

## Features

- User authentication and authorization
- Create, read, update, and delete tasks (CRUD operations)
- Task categorization and prioritization
- Responsive and user-friendly interface
- Organized backend architecture

## Future Enhancements

- RESTful API endpoints using Django REST Framework
- Advanced filtering and sorting options
- User profile and preferences management
- Email notifications for task deadlines
- Task analytics and reporting

## License

This project is open source and available under the MIT License.

## Contact

For more information about this Task Manager project, please contact the development team.

---

<p align="center">Made with ❤️ using Django</p>
