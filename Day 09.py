# EVEN OR ODD NUMBER CHECKER
number = int(input("Enter a number: "))
if number%2 ==0:
    print(number , "is a even number")
elif number%2!=0:
    print(number , "is a odd number")
# POSITIVE NEGATIVE CHECKE
number = int(input("Enter a number: "))
if number>0 :
    print(number , "is a positive number") 
elif number<0 :
    print(number , "is a negative number")
else:
    print(number ,"is a zero value")
# LARGEST OF THREE NUMBERS
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))
if a>=b and a>=c :
    print(a , "is a largest number")
elif b>=c and b>=a :
    print(b , "is a largest number")
else:
    print(c , "is a largest number")
# GRADE CALCULATOR
marks = int(input("Enter the student marks: "))
if marks<0 or marks>100:
    print("Invalid marks")
elif marks>=90 :
    print("Grade A")
elif marks>=80 :
    print("Grade B")
elif marks>=70:
    print("Grade C")
elif marks>=60:
    print("Grade D")
else:
    print("Fail")
# LEAP YEAR CHECKER
year = int(input("Enter year: "))
if year%400==0 :
    print(year , "is a leap year")
elif year%100==0:
    print(year , "is not a leap year")
elif year % 4 == 0:
    print(year , "is a leap year")
else:
    print( year , "not a leap year")
# LOGIN VAIDATION
username = input("Enter username: ")
password = input("Enter password: ")
if username =="mounikapateldeshetty" and password == "nani":
    print("LOGIN VALIDATION SUCESSFUL")
else:
    print("LOGIN VALIDATION UNSUCESSFUL")
# ELECTRICITY BILL CALCULATOR
units = int(input("Enter the current bill units: "))
if units <=100:
    bill = units*2
elif units <=200:
    bill = units*3
elif units >200:
    bill = units*5
print('ELECTRICITY BILL: ' , units , "Rs")