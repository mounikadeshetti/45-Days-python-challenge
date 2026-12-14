# using append() method 
# printing fav subjects
fav_subjects = []
i = 1
while i <= 5 :
    name = input("Enter favourite subject: ")
    fav_subjects.append(name)
    i = i+1
print(fav_subjects)
# collecting numbers 
numbers_total = int(input("Enter how many numbers do you want to print?"))
numbers = []
i = 1 
while i <= numbers_total :
    num = int(input("enter a number :"))
    numbers.append(num)
    i = i+1
print(numbers)
# adding shopping cart 
shopping_cart = []
for i in range(4) :
    products = input("Add the product: ")
    shopping_cart.append(products)
print("Products: " , shopping_cart)
# using insert() 
subjects = ["maths" , "science" , "english"]
subjects . insert(1,"python")
print(subjects )
student_names = []
for i in range(4) :
    name = input("Enter student name: ")
    student_names.append(name)
student_names.insert(0,"Mounika")
print(student_names)
cart = ["pencil" , "pen" , "book"]
new_product = input("Enter the new product name: ")
position =int(input("Enter the position where do you want to insert: "))
cart.insert(position , new_product)
print(cart)
# using extend function
subjects = ["Maths", "Science", "English"]

new_subjects = ["Python", "Java"]
subjects.extend(new_subjects)
print(subjects)