# Django TODO App

A simple yet powerful task management application built with Django. Create, update, delete, and organize your tasks with ease using a clean and intuitive web interface.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Recent Updates](#recent-updates)
- [Future Enhancements](#future-enhancements)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- ✅ **Create Tasks** - Add new tasks with title, priority, and due date
- ✅ **Update Tasks** - Edit task details and mark as completed
- ✅ **Delete Tasks** - Remove tasks from your list
- ✅ **Search Functionality** - Find tasks quickly with search queries
- ✅ **Pagination** - Navigate through tasks with paginated pages
- ✅ **Priority Levels** - Categorize tasks by priority
- ✅ **Due Dates** - Set and track task deadlines
- ✅ **Responsive Design** - Beautiful Bootstrap UI that works on all devices

## 📁 Project Structure

```
TODO App/
├── todo_project/          # Main project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── tasks/                 # Main app for task management
│   ├── migrations/        # Database migrations
│   ├── templates/         # HTML templates
│   │   ├── base.html      # Base template
│   │   ├── task_list.html # Task list view
│   │   ├── add_task.html  # Add task form
│   │   └── update_task.html # Update task form
│   ├── models.py          # Task model definition
│   ├── views.py           # View logic
│   ├── urls.py            # App URL routing
│   ├── forms.py           # Django forms
│   ├── admin.py           # Admin configuration
│   └── tests.py           # Unit tests
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── CHANGES_MADE.md        # Recent fixes and updates
```

## 📦 Requirements

- Python 3.8+
- Django 4.0+
- Django Forms
- Bootstrap 5

## 🚀 Installation

### 1. Clone or Download the Project
```bash
cd "TODO App"
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply Migrations
```bash
python manage.py migrate
```

### 5. Create a Superuser (Optional - for admin panel)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```

The app will be available at `http://127.0.0.1:8000/`

## 💻 Usage

### View All Tasks
Navigate to the home page to see all your tasks with pagination.

### Create a New Task
1. Click the "Add New Task" button
2. Fill in the task details:
   - **Title**: Task name (required)
   - **Priority**: Low, Medium, or High
   - **Due Date**: When the task is due
   - **Completed**: Check to mark as completed
3. Click "Add Task" to save

### Update a Task
1. Click the "Edit" button on any task
2. Modify the details as needed
3. Click "Update Task" to save changes

### Delete a Task
1. Click the "Delete" button on any task
2. Task will be removed immediately

### Search Tasks
Use the search bar to find tasks by title or keywords. Results maintain pagination.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | View all tasks (paginated) |
| GET | `/?search=query` | Search tasks |
| GET | `/add/` | Add task form page |
| POST | `/add/` | Create new task |
| GET | `/update/<id>/` | Edit task form page |
| POST | `/update/<id>/` | Update task details |
| GET | `/delete/<id>/` | Delete task |

## 📝 Recent Updates (v1.1)

See [CHANGES_MADE.md](CHANGES_MADE.md) for detailed information about recent bug fixes:

- ✅ Fixed form field widget placement for completed checkbox
- ✅ Corrected URL parameter type from slug to integer
- ✅ Added pagination UI navigation
- ✅ Added completed checkbox to add task form

## 🎯 Future Enhancements

- [ ] Add task description field
- [ ] Filter tasks by priority and completion status
- [ ] Due date notifications and reminders
- [ ] Dashboard with task statistics
- [ ] User authentication for multi-user support
- [ ] Task categories and tags
- [ ] Recurring tasks
- [ ] Export tasks to CSV/PDF

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Issues
```bash
python manage.py flush  # Clear database
python manage.py migrate  # Reapply migrations
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Django System Check
```bash
python manage.py check
```

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Created as a simple task management solution for personal productivity.

---

**Happy task tracking! 🚀**"# TODO-APPLICATION" 
