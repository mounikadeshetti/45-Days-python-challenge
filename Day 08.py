# arithmetic operations
#  BASIC ARITHEMETIC CALCULATOR
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
print("ADDITION: " ,a + b)
print("SUBTRACTION: " , a - b)
print("MULTIPLICATION: " , a * b)
print("DIVISION: " , a / b)
print("FLOOR DIVISION: " , a // b)
print("MODULUS: " , a % b)
print("EXPONENTATION: " , a ** b)
# SHOOPING BILL CALCULATOR
product = input("ENTER PRODUCT NAME: ")
price = float(int(input("ENTER PRICE: ")))
quantity = int(input("ENTER NUMBER OF ITEMS: "))
total = price*quantity 
discount = total*20/100
final_amount = total-discount
print("Product name: " , product)
print("Price: " , price)
print("Quantity: " , quantity)
print("Total: " , total)
print("Discount amount: " , discount)
print("FINAL BILL: " , final_amount)
# STUDDENTS MARKS CALCULATOR
name = input("Enter student name: ")
telugu = float(input("Enter marks in telugu: "))
english = float(input("Enter marks in english: "))
maths = float(input("Enter marks in maths: " ))
science = float(input("Enter marks in science: "))
social = float(input("Enter marks in social: "))
total = telugu + english + maths + science + social 
average = total/5
percentage = total/500*100
print("STUDENT NAME: " , name)
print("TELUGU MARKS: " , telugu)
print("ENGLISH MARKS: " , english)
print("MATHS MARKS: " , maths)
print("SCIENCE MARKS: " , science)
print("SOCIAL MARKS: " , social)
print("TOTAL MARKS: " , total)
print("AVERAGE MARKS: " , average)
print("PERCENTAGE%:  " , percentage)
# COMPARISON OPERATORS
# age comparison
a = int(input("Enter first person age: "))
b = int(input("Enter second person age: "))
c = a==b
d = a>b
e = a<b
print("Is both ages are equal: " , c)
print("Is first person age greater than the second person age: " , d)
print("Is first person age is less than second persoon age: " , e)
# ASSIGNMENT OPERATORS
# BANK BALANCE UPDATER
balance = float(input("Enter initial bank balance: "))
deposit = float(int(input("Enter deposit amount: ")))
balance += deposit
withdrawal = float(input("Enter withdrawal amount: "))
balance -= withdrawal
print("FINAL BANK BALANCE:", balance)
# LOGICAL OPERATORS 
# age eligibilty checker 
age = int(input("Enter your age: "))
print("ELIGIBLE: " , age>= 18 and age<= 60)
# BITWISE OPERATORS
# bitwise calculator
a = 10
b = 5
print("Bitwise AND: " , a&b)
print("Bitwise OR: " , a|b)
print("Bitwise XOR: " , a^b)
print("Bitwise NOT: " , ~b)
print("Bitwise left shift: " , a<<2)
print("Bitwise right shift: " , a>>2)
# MEMBERSHIP OPERATOR
# product availability checker 
products = {"tshirt" , "baggy pant" , "sandal" , "lipstick" , "kajal"}
search_product ="comb"
print(search_product in products)
print(search_product not in products)
# IDENTITY OPERATORS
# student data comparison
student1 = ["telugu" , "hindi" , "english"]
student2 = student1
student3 =["telugu" , "hindi" , "english"]
print(student1==student2)
print(student1 is student2)
print(student1 is student3)
print(student1==student3)
print(student1 is not student3)
# OPERATOR PRECEDENCE AND ASSOCIATIVITY
a = 10 + 5 * 2
print(a)
a = (10 + 5) * 2
print(a)
a = 20 - 5 - 3
print(a)