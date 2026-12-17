subjects = ("Python", "Java", "SQL", "Statistics", "Mathematics")
student = input("Enter subject name: ")
student = student.casefold()
subjects = tuple(subject.casefold() for subject in subjects)
if student in subjects :
    print("ENTERED SUBJECT IS AVAILABLE!")
else: 
    print("ENTERED SUBJECT IS NOT AVAILABLE")
courses = ("Python", "Java", "SQL")
new_courses = ["Data Science" , "Python" , "AI"]
total_courses = tuple(new_courses)
extra_courses = ["Machine Learning", "Statistics"]
extra_course = tuple(extra_courses)
total = courses+total_courses+extra_course
print(total)
# students marks 
marks = (85, 92, 76, 89, 95, 68)
# frst student marks 
print("Frst student marks: " , marks[0])
print("Last student marks: " , marks[-1])
print("third student marks : " , marks[2])
position = int(input("Enter the position of the marks: "))
if position >= 1 and position <= len(marks):
    print("Student marks:", marks[position - 1])
else:
    print("Invalid position!")
attendance = ("Present", "Absent", "Present", "Present", "Absent", "Present", "Present")
print(attendance[0:2])
print(attendance[4:])
print(attendance[::2])
print(attendance[::-1])

# muscium ticket booking system
original_categories = ("General", "Student", "Premium", "Family")
another_category = 'Researcher'
new_category = original_categories + (another_category,)

if another_category in original_categories : 
    print("Another category is available in original categories")
else: 
    print("It's not available!")

if another_category in new_category : 
    print("Another category is available in original categories")
else: 
    print("It's not available!")

print("ORIGINAL: " ,original_categories)
print("UPDATED: " , new_category)
available_requests = []
unavailable_requests = []
available = ("General", "Student", "Premium", "Family")
requested = ["Student", "Researcher", "Family", "VIP", "General"]
for category in requested :
    if category in available: 
    
        available_requests.append(category)
    else:

        unavailable_requests.append(category)

    
print("Available:", available_requests)
print("Unavailable:", unavailable_requests)
print("Unavailable count:", len(unavailable_requests))

# online grocerry purchaser
purchases = ("Milk", "Bread", "Eggs", "Milk",
    "Rice", "Bread", "Milk", "Apples",
    "Eggs", "Rice", "Milk")
products = ("Milk", "Bread", "Eggs", "Rice", "Apples")
for item in purchases:
    print("product name: " , item)
    print("purchases: " , purchases.count(item),"items")
    print("position: " , purchases.index(item))

     



