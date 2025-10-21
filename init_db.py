import sqlite3

def create_database():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    
    # Create students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            date_of_birth DATE,
            gender TEXT,
            address TEXT,
            enrollment_date DATE NOT NULL,
            class_name TEXT,
            section TEXT
        )
    ''')
    
    # Insert sample data
    sample_students = [
        ('STD001', 'John', 'Doe', 'john.doe@email.com', '123-456-7890', 
         '2000-05-15', 'Male', '123 Main St', '2023-09-01', '10th Grade', 'A'),
        ('STD002', 'Jane', 'Smith', 'jane.smith@email.com', '987-654-3210', 
         '2001-03-22', 'Female', '456 Oak Ave', '2023-09-01', '10th Grade', 'B'),
        ('STD003', 'Mike', 'Johnson', 'mike.johnson@email.com', '555-123-4567', 
         '2000-11-08', 'Male', '789 Pine Rd', '2023-09-01', '11th Grade', 'A')
    ]
    
    cursor.executemany('''
        INSERT OR IGNORE INTO students 
        (student_id, first_name, last_name, email, phone, date_of_birth, 
         gender, address, enrollment_date, class_name, section)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', sample_students)
    
    conn.commit()
    conn.close()
    print("Database created successfully with sample data!")

if __name__ == '__main__':
    create_database()
