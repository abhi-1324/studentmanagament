Student Management System

This project was scaffolded from `student-management-guide.md` and contains a simple Flask + SQLite student management application.

Quick start (Windows PowerShell):

# Create a virtual environment and activate it
python -m venv venv; & .\venv\Scripts\Activate.ps1

# Install Flask
pip install Flask

# Initialize the database (creates students.db with sample data)
python init_db.py

# Run the app
python app.py

Open http://127.0.0.1:5000 in your browser.
