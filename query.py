import sqlite3

def get_all_students():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT *FROM student")
    students = cursor.fetchall()
    
    print("\nAll Students")
    print("ID | Name                   | Age | Grade | Marks | Tecaher ID")
    print("--------------------------------------------------------------")
    for student in students:
        print(f"{student[0]:2} | {student[1]:<16} | {student[2]:3} | {student[3]:5}| {student[4]:5}| {student[5]:10}")
        
    conn.close()
get_all_students()