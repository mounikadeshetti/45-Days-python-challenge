# CONVERTING INTO INTEGERS
a= "100"
b = int(a)
print(b)
print(type(b))
# CONVERTING INTO FLOATS
x = 25
y = float(x)
print(y)
print(type(y))

a = "58.8"
b = float(a)
print(type(b))
print(b)
# CONVERTING INTO STRINGS
x = 254
y = str(x)
print(y)
print(type(y))
# 2
i = 25.4
j = str(i)
print(j)
print(type(j))
# CONVERTING INTO BOOLEAN VALUES
print(bool(0))
print(bool(25))
print(bool(-5))
print(bool("python"))
print(bool(""))
print(bool(" "))
print(bool(0.0))
print(bool(-1))
print(bool("false"))
print(bool(" "))
print(bool(None))
# CONVERTING STRING INTO AN INTEGERR
a = "100"
b = int(a)
print(b)
print(type(b))
# CONVERTING INTEGER TO FLOAT
price = 250
discount = float(price)
print(discount)
print(type(discount))
# CONVERT INTEGER TO STRING
i = 25
j = str(i)
print(j)
print(type(j))
# BOOLEAN
a = 0
b = 1
c = ""
d = "python"
print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
# STUDENT MARKS CALCULATOR
sub1 = input("Enter marks in maths: ")
sub2 = input("Enter marks in science: ")
marks =int(sub1)+int(sub2)
print("MATHS MARKS: " , sub1)
print("SCIENCE MARKS: " , sub2)
print("TOTAL MARKS: " , marks)
# STUDENT MARKS CALCULATOR 2.O
sub1 = int(input("marks in maths: "))
sub2 = int(input("marks in science: "))
sub3 = int(input("marks in english: "))
total = sub1+sub2+sub3
average = total/3
print("MATHS MARKS: " , sub1)
print("SCIENCE MARKS: ", sub2)
print("ENGLISH MARKS: " , sub3)
print("TOTAL MARKS: " , total)
print("AVERAGE MARKS: " , average)
# SHOPPING BILL CALCULATOR
product = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantiy: "))
total_bill = price*quantity
print("PRODUCT NAME: " , product)
print("PRODUCT PRICE: " , price)
print("PRODUCT QUANTITY: " , quantity)
print("TOTAL BILL: " , total_bill)
# AGE CALCULATOR
birth_year = int(input("Enter your birth year: "))
current_year = 2026
current_age = current_year-birth_year
print("BIRTH YEAR: " , birth_year)
print("CURRENT YEAR: " , current_year)
print("AGE: " , current_age)
