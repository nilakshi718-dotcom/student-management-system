import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
     ID INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL,
    marks INTEGER NOT NULL
 )
 """)

def add_student(name, marks):
    cursor.execute("INSERT INTO students(name, marks) VALUES (?,?)",(name,marks))
    conn.commit()
    print(f"Student added successfully.")


def show_students():
    cursor.execute("SELECT * FROM students")
    row = cursor. fetchall()
    print("\n =========== student list =========")
    for student in row:
        print(f"ID: {student[0]}, name : {student[1]}, Marks : {student[2]}")


def update_student(student_id, new_marks):
    cursor.execute("UPDATE students SET marks = ? WHERE id =?",(new_marks, student_id))
    conn.commit()
    print(f"student ID updated successfully.")



def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id =?",(student_id,))
    conn.commit()
    print(f"Student ID deleted successfully,")


def menu( ):
    while True:
        print("\n ============================= Student Management Project via SQLITE DB=====")
        print("1. Add student")
        print("2. show All students")
        print("3. Update student")
        print("4. Delete student")
        print("5. Exit")

        choice= input ("enter your choice(1-5):")

        if choice =='1':
            name = input("enter student name:")
            marks =input("enter student marks:")
            add_student(name, marks)
        elif choice == '2':
            show_students()
        elif choice == '3':
            student_id = input("enter student ID to update:")
            new_marks = input("enter new marks:")
            update_student(student_id, new_marks)
        elif choice == '4':
            student_id = input("enter student ID to delete:")
            delete_student(student_id)
        elif choice == '5':
            print("existing the system. Goodbye!")
            break
        else:
            print("Invalid choice. please try again.")



if __name__ == "__main__":
     menu()
     conn.close()

