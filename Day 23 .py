# functions 
# logic question 1 
def student_welcome () :
    print("Welcome to ABC college!")
    print("Student portal opened")
    print("Have a great learning journey")
student_welcome()
student_welcome()

# College Event Attendance System
# logic question 2 
def check_attendance() :
    name = input("Enter you name : ")
    attendance = int(input("Enter your attendence percentage: "))
    if attendance >= 75 : 
        print(name)
        print("Eligible to attend the event")
    else :
        print(name)
        print("Not eligible to attend the event")
check_attendance()
check_attendance()

# logic question 2 
# College Student Performance Analyzer
def analyze_students() :
    students = int(input("Enter how many students? "))
    students_name = []
    marks = []
    for student in range(students) :
        name = input("Enter your name: ")
        students_name.append(name)
        score = int(input("Enter your marks: "))
        marks.append(name)
        if score >= 90 :
            print(name ,"-", score ,"-" , "EXCELLENT!!")
        elif score >=75 :
            print(name ,"-", score ,"-" , "GOOD!")
        elif score >= 50 :
            print(name ,"-", score ,"-" , "AVERAGE")
        elif score < 50 :
            print(name ,"-", score ,"-" , "Needs improvement")
analyze_students()
