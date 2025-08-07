import sqlite3
from sqlite3 import Error
import os

def create_connection(db_file):
    """ Create a database connection to a SQLite database """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to {db_file}, SQLite version {sqlite3.version}")
        return conn
    except Error as e:
        print(e)

    return conn

def create_tables(conn):
    """ Create tables in the SQLite database """
    try:
        cursor = conn.cursor()

        # Create teacher table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS teacher (
                teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                subject TEXT NOT NULL,
                email TEXT UNIQUE,
                hire_date TEXT
            )
        """)

        # Create student table with foreign key to teacher
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                grade INTEGER,
                marks INTEGER,
                teacher_id INTEGER,
                FOREIGN KEY (teacher_id) REFERENCES teacher (teacher_id)
            )
        """)

        print("Tables created successfully")
    except Error as e:
        print(e)

def insert_sample_data(conn):
    """ Insert sample data into the tables """
    try:
        cursor = conn.cursor()

        # Insert teachers
        teachers = [
            ('John Smith', 'Mathematics', 'john.smith@school.edu', '2015-08-15'),
            ('Sarah Johnson', 'Science', 'sarah.j@school.edu', '2015-03-22'),
            ('Michael Brown', 'English', 'michael.b@school.edu', '2018-01-16'),
            ('Emily Davis', 'History', 'emily.d@school.edu', '2016-09-05'),
            ('Robert Wilson', 'Computer Science', 'robert.w@school.edu', '2019-11-18'),
            ('Laura Adams', 'Physics', 'laura.a@school.edu', '2017-02-10'),
            ('David Clark', 'Chemistry', 'david.c@school.edu', '2016-04-12'),
            ('Anna Lee', 'Biology', 'anna.l@school.edu', '2018-07-20'),
            ('James Taylor', 'Geography', 'james.t@school.edu', '2019-01-25'),
            ('Rachel Moore', 'Art', 'rachel.m@school.edu', '2020-05-30')
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO teacher (name, subject, email, hire_date)
            VALUES (?, ?, ?, ?)
        """, teachers)

        # Insert students with marks and teacher references
        students = [
            ('Alice Johnson', 15, 10, 85, 1),  # Taught by John Smith
            ('Bob Williams', 16, 11, 78, 1),
            ('Charlie Brown', 14, 9, 92, 2),  # Taught by Sarah Johnson
            ('Diana Miller', 15, 10, 65, 2),
            ('Ethan Davis', 17, 12, 88, 3),  # Taught by Michael Brown
            ('Fiona Wilson', 16, 11, 70, 3),
            ('George Moore', 15, 10, 95, 4),  # Taught by Emily Davis
            ('Hannah Taylor', 14, 9, 82, 4),
            ('Ian Anderson', 16, 11, 77, 5),  # Taught by Robert Wilson
            ('Jessica Thomas', 15, 10, 90, 5)
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO student (name, age, grade, marks, teacher_id)
            VALUES (?, ?, ?, ?, ?)
        """, students)

        conn.commit()
        print("Sample data inserted successfully")

    except Error as e:
        print(e)

def main():
    database = "school.db"

    # Create a database connection
    conn = create_connection(database)

    if conn is not None:
        # Create tables
        create_tables(conn)

        # Insert data
        insert_sample_data(conn)

        # Close the connection
        conn.close()
        print("Database operations completed")
    else:
        print("Error! Cannot create the database connection.")

if __name__ == "__main__":
    main()