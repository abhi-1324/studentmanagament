from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/students')
def view_students():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students ORDER BY last_name').fetchall()
    conn.close()
    return render_template('view_students.html', students=students)

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        student_id = request.form['student_id']
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        phone = request.form['phone']
        date_of_birth = request.form['date_of_birth']
        gender = request.form['gender']
        address = request.form['address']
        class_name = request.form['class_name']
        section = request.form['section']
        enrollment_date = datetime.now().strftime('%Y-%m-%d')
        
        try:
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO students 
                (student_id, first_name, last_name, email, phone, date_of_birth, 
                 gender, address, enrollment_date, class_name, section)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (student_id, first_name, last_name, email, phone, date_of_birth,
                  gender, address, enrollment_date, class_name, section))
            conn.commit()
            conn.close()
            flash('Student added successfully!', 'success')
            return redirect(url_for('view_students'))
        except sqlite3.IntegrityError:
            flash('Student ID or Email already exists!', 'error')
            
    return render_template('add_student.html')

@app.route('/student/<int:id>')
def student_detail(id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()
    conn.close()
    if student is None:
        flash('Student not found!', 'error')
        return redirect(url_for('view_students'))
    return render_template('student_detail.html', student=student)

@app.route('/edit_student/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()
    
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        phone = request.form['phone']
        date_of_birth = request.form['date_of_birth']
        gender = request.form['gender']
        address = request.form['address']
        class_name = request.form['class_name']
        section = request.form['section']
        
        try:
            conn.execute('''
                UPDATE students 
                SET first_name=?, last_name=?, email=?, phone=?, date_of_birth=?, 
                    gender=?, address=?, class_name=?, section=?
                WHERE id=?
            ''', (first_name, last_name, email, phone, date_of_birth,
                  gender, address, class_name, section, id))
            conn.commit()
            conn.close()
            flash('Student updated successfully!', 'success')
            return redirect(url_for('view_students'))
        except sqlite3.IntegrityError:
            flash('Email already exists!', 'error')
    
    conn.close()
    return render_template('edit_student.html', student=student)

@app.route('/delete_student/<int:id>')
def delete_student(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM students WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Student deleted successfully!', 'success')
    return redirect(url_for('view_students'))

if __name__ == '__main__':
    app.run(debug=True)
