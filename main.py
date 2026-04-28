# Unisa Student Management System
# CONSTANTS

PENDING_FILE = "pending.txt"
APPROVED_FILE = "students.txt"
RECORD_FILE = "records.txt"

ADMIN_USERNAME = "unisa"
ADMIN_PASSWORD = "1234"

STAFF_USERNAME = "chief"
STAFF_PASSWORD = "1234"



# HELPER FUNCTION

def student_exists(student_id, file_name):
    try:
        file = open(file_name, "r")
        records = file.readlines()
        file.close()

        for r in records:
            data = r.strip().split(",")
            if data[0] == student_id:
                return True
        return False
    except:
        return False



# STUDENT REGISTRATION

def register_student():
    print("\n===== STUDENT REGISTRATION =====")

    student_id = input("Enter ID: ")

    # Prevent duplicate
    if student_exists(student_id, APPROVED_FILE) or student_exists(student_id, PENDING_FILE):
        print("Student already registered!")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    file = open(PENDING_FILE, "a")
    file.write(student_id + "," + name + "," + age + "," + course + "\n")
    file.close()

    print("Registration submitted! Wait for admin approval.")



# LOGIN SYSTEM

def login():
    print("\n===== LOGIN =====")
    print("1. Admin")
    print("2. Staff")
    print("3. Student")

    choice = input("Select role: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("Welcome Admin!")
            return "admin"

    elif choice == "2":
        username = input("Username: ")
        password = input("Password: ")

        if username == STAFF_USERNAME and password == STAFF_PASSWORD:
            print("Welcome Staff!")
            return "staff"

    elif choice == "3":
        student_id = input("Enter Student ID: ")

        if student_exists(student_id, APPROVED_FILE):
            print("Welcome Student!")
            return student_id
        else:
            print("Not approved or not registered.")

    print("Invalid login.")
    return None



# APPROVE STUDENTS

def approve_students():
    print("\n--- Pending Registrations ---")

    try:
        file = open(PENDING_FILE, "r")
        records = file.readlines()
        file.close()

        if len(records) == 0:
            print("No pending students.")
            return

        for i in range(len(records)):
            print(i + 1, ":", records[i].strip())

        choice = input("Enter number to approve (0 to cancel): ")

        if choice == "0":
            return

        index = int(choice) - 1
        approved_student = records[index]

        # Move to approved
        file = open(APPROVED_FILE, "a")
        file.write(approved_student)
        file.close()

        # Remove from pending
        file = open(PENDING_FILE, "w")
        for i in range(len(records)):
            if i != index:
                file.write(records[i])
        file.close()

        print("Student approved!")

    except:
        print("No pending file.")



# VIEW STUDENTS

def view_students():
    try:
        file = open(APPROVED_FILE, "r")
        records = file.readlines()
        file.close()

        for r in records:
            print(r.strip())

    except:
        print("No students found.")



# CALCULATIONS

def calculate_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def calculate_promotion(score, attendance):
    if score >= 50 and attendance >= 60:
        return "Promoted"
    else:
        return "Not Promoted"



# ADD RECORD

def add_record():
    print("\n--- Add Student Record ---")

    student_id = input("Enter Student ID: ")

    if not student_exists(student_id, APPROVED_FILE):
        print("Student not approved!")
        return

    score = int(input("Enter Score: "))
    attendance = int(input("Enter Attendance: "))

    grade = calculate_grade(score)
    promotion = calculate_promotion(score, attendance)

    file = open(RECORD_FILE, "a")
    file.write(student_id + "," + str(score) + "," + grade + "," +
               str(attendance) + "," + promotion + "\n")
    file.close()

    print("Record added!")



# VIEW ALL RECORDS

def view_records():
    try:
        file = open(RECORD_FILE, "r")
        records = file.readlines()
        file.close()

        for r in records:
            print(r.strip())

    except:
        print("No records found.")



# STUDENT VIEW OWN RECORD

def student_view(student_id):
    print("\n--- Your Result ---")

    try:
        file = open(RECORD_FILE, "r")
        records = file.readlines()
        file.close()

        found = False

        for r in records:
            data = r.strip().split(",")

            if data[0] == student_id:
                print("Score:", data[1])
                print("Grade:", data[2])
                print("Attendance:", data[3])
                print("Promotion:", data[4])
                found = True

        if not found:
            print("No result available yet.")

    except:
        print("No records file.")



# MENUS

def admin_menu():
    while True:
        print("\nADMIN MENU")
        print("1. Approve Students")
        print("2. View Students")
        print("3. View Records")
        print("4. Logout")

        choice = input("Choice: ")

        if choice == "1":
            approve_students()
        elif choice == "2":
            view_students()
        elif choice == "3":
            view_records()
        elif choice == "4":
            break


def staff_menu():
    while True:
        print("\nSTAFF MENU")
        print("1. Add Record")
        print("2. View Records")
        print("3. Logout")

        choice = input("Choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            break



# MAIN

def main():
    while True:
        print("\nwelcome to Unisa Student Management System")
        print("\nMAIN MENU")
        print("1. Register Student")
        print("2. Login")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            user = login()

            if user == "admin":
                admin_menu()
            elif user == "staff":
                staff_menu()
            elif user is not None:
                student_view(user)

        elif choice == "3":
            break



# START

main()# Unisa Student Management System
# CONSTANTS

PENDING_FILE = "pending.txt"
APPROVED_FILE = "students.txt"
RECORD_FILE = "records.txt"

ADMIN_USERNAME = "unisa"
ADMIN_PASSWORD = "1234"

STAFF_USERNAME = "chief"
STAFF_PASSWORD = "1234"



# HELPER FUNCTION

def student_exists(student_id, file_name):
    try:
        file = open(file_name, "r")
        records = file.readlines()
        file.close()

        for r in records:
            data = r.strip().split(",")
            if data[0] == student_id:
                return True
        return False
    except:
        return False



# STUDENT REGISTRATION

def register_student():
    print("\n===== STUDENT REGISTRATION =====")

    student_id = input("Enter ID: ")

    # Prevent duplicate
    if student_exists(student_id, APPROVED_FILE) or student_exists(student_id, PENDING_FILE):
        print("Student already registered!")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    file = open(PENDING_FILE, "a")
    file.write(student_id + "," + name + "," + age + "," + course + "\n")
    file.close()

    print("Registration submitted! Wait for admin approval.")



# LOGIN SYSTEM

def login():
    print("\n===== LOGIN =====")
    print("1. Admin")
    print("2. Staff")
    print("3. Student")

    choice = input("Select role: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("Welcome Admin!")
            return "admin"

    elif choice == "2":
        username = input("Username: ")
        password = input("Password: ")

        if username == STAFF_USERNAME and password == STAFF_PASSWORD:
            print("Welcome Staff!")
            return "staff"

    elif choice == "3":
        student_id = input("Enter Student ID: ")

        if student_exists(student_id, APPROVED_FILE):
            print("Welcome Student!")
            return student_id
        else:
            print("Not approved or not registered.")

    print("Invalid login.")
    return None



# APPROVE STUDENTS

def approve_students():
    print("\n--- Pending Registrations ---")

    try:
        file = open(PENDING_FILE, "r")
        records = file.readlines()
        file.close()

        if len(records) == 0:
            print("No pending students.")
            return

        for i in range(len(records)):
            print(i + 1, ":", records[i].strip())

        choice = input("Enter number to approve (0 to cancel): ")

        if choice == "0":
            return

        index = int(choice) - 1
        approved_student = records[index]

        # Move to approved
        file = open(APPROVED_FILE, "a")
        file.write(approved_student)
        file.close()

        # Remove from pending
        file = open(PENDING_FILE, "w")
        for i in range(len(records)):
            if i != index:
                file.write(records[i])
        file.close()

        print("Student approved!")

    except:
        print("No pending file.")



# VIEW STUDENTS

def view_students():
    try:
        file = open(APPROVED_FILE, "r")
        records = file.readlines()
        file.close()

        for r in records:
            print(r.strip())

    except:
        print("No students found.")



# CALCULATIONS

def calculate_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def calculate_promotion(score, attendance):
    if score >= 50 and attendance >= 60:
        return "Promoted"
    else:
        return "Not Promoted"



# ADD RECORD

def add_record():
    print("\n--- Add Student Record ---")

    student_id = input("Enter Student ID: ")

    if not student_exists(student_id, APPROVED_FILE):
        print("Student not approved!")
        return

    score = int(input("Enter Score: "))
    attendance = int(input("Enter Attendance: "))

    grade = calculate_grade(score)
    promotion = calculate_promotion(score, attendance)

    file = open(RECORD_FILE, "a")
    file.write(student_id + "," + str(score) + "," + grade + "," +
               str(attendance) + "," + promotion + "\n")
    file.close()

    print("Record added!")



# VIEW ALL RECORDS

def view_records():
    try:
        file = open(RECORD_FILE, "r")
        records = file.readlines()
        file.close()

        for r in records:
            print(r.strip())

    except:
        print("No records found.")



# STUDENT VIEW OWN RECORD

def student_view(student_id):
    print("\n--- Your Result ---")

    try:
        file = open(RECORD_FILE, "r")
        records = file.readlines()
        file.close()

        found = False

        for r in records:
            data = r.strip().split(",")

            if data[0] == student_id:
                print("Score:", data[1])
                print("Grade:", data[2])
                print("Attendance:", data[3])
                print("Promotion:", data[4])
                found = True

        if not found:
            print("No result available yet.")

    except:
        print("No records file.")



# MENUS

def admin_menu():
    while True:
        print("\nADMIN MENU")
        print("1. Approve Students")
        print("2. View Students")
        print("3. View Records")
        print("4. Logout")

        choice = input("Choice: ")

        if choice == "1":
            approve_students()
        elif choice == "2":
            view_students()
        elif choice == "3":
            view_records()
        elif choice == "4":
            break


def staff_menu():
    while True:
        print("\nSTAFF MENU")
        print("1. Add Record")
        print("2. View Records")
        print("3. Logout")

        choice = input("Choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            break



# MAIN

def main():
    while True:
        print("\nwelcome to Unisa Student Management System")
        print("\nMAIN MENU")
        print("1. Register Student")
        print("2. Login")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            user = login()

            if user == "admin":
                admin_menu()
            elif user == "staff":
                staff_menu()
            elif user is not None:
                student_view(user)

        elif choice == "3":
            break



# START

main()