# Student Portal Management System

A comprehensive Django-based application for managing student and employee records, featuring session management, user registration, and data visualization.

## 🚀 Features

- **User Management**: Custom user model implementation for flexible authentication.
- **Student Management**: Register, view, and manage student details.
- **Employee Management**: Functionality to handle employee records.
- **Session Handling**: Demonstrations of Django's session framework (Set, Get, and Delete sessions).
- **Modern UI**: Backend powered by Django 6.0 with a clean and functional interface.

## 🛠️ Tech Stack

- **Backend**: Python 3.10+
- **Framework**: Django 6.0
- **Database**: SQLite (Default)
- **Styling**: HTML/CSS

## 📂 Project Structure

```text
hosting/
│
├── Studentportal/          # Main Django project directory
│   ├── Home/               # App for home and general management
│   ├── student/            # App for student-specific logic
│   ├── teacher/            # App for teacher-specific logic (Work in Progress)
│   ├── Studentportal/      # Project settings and configuration
│   └── manage.py           # Django command-line utility
│
├── .gitignore              # Files to ignore in Git
└── README.md               # Project documentation
```

## ⚙️ Setup and Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/abhi963007/quest-Hosting.git
   cd quest-Hosting
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   *(Ensure you have Django 6.0 installed)*
   ```bash
   pip install django
   ```

4. **Apply migrations**:
   ```bash
   python Studentportal/manage.py migrate
   ```

5. **Run the development server**:
   ```bash
   python Studentportal/manage.py runserver
   ```

6. **Access the application**:
   Open your browser and go to `http://127.0.0.1:8000/`

## 📝 Usage

- Access the **Home** page to see the landing and registration options.
- Use the **Student** section to manage student profiles.
- Explore the **Session** urls at `/set_session/` and `/get_session/` to see session management in action.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---
*Created by [abhi963007](https://github.com/abhi963007)*
