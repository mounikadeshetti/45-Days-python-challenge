# WHILE LOOP PROGRAMS 
number = 1
while number<=10:
    print(number)
    number = number+1

count = 0
while count <=5:
    print("I'm learning python")
    count = count+1
# even numbers
number = 2 
while number <= 20:
    print(number)
    number = number+2
numbers = 10
while numbers >=1 :
    print(numbers)
    numbers = numbers-1
numbers = 1
while numbers <= 15:
    print(numbers)
    numbers = numbers+2
numbers = 20
while numbers >= 1:
    print(numbers)
    numbers = numbers-2
# Natural numbers 
natural_numbers = 1
while natural_numbers<=25 :
    print(natural_numbers)
    natural_numbers = natural_numbers+1
number = 3 
while number <=30:
    print(number)
    number = number+3
# SUM OF NUMBERS
numbers = 1
total = 0
while numbers <= 10:
    total = total+numbers
    numbers = numbers+1
print( "SUM : ", total)
# sum of even numbers
numbers = 2 
total = 0
while numbers <= 10 :
    total = total+numbers
    numbers = numbers+2
print("EVEN SUM :" , total)
# counting digits 
number = 9876
count = 0 
while number > 0 :
    number = number//10
    count = count + 1 
print(count)
number = 123456789
count = 0 
while number > 0:
    number = number//10
    count = count + 1
print(count)
# reversing  a number 
number = 5678
reverse = 0
while number > 0 :
    digit = number % 10
    reverse = reverse*10 + digit
    number = number // 10
print(reverse)
number = 1205
reverse = 0 
while number > 0 :
    value = number % 10
    reverse = reverse * 10 + value 
    number = number // 10
print(reverse)
# PASSWORD CHECKER 
correct_password = 2648 
attempts = 0 
success = False 
while attempts< 3 and success == False : 
    password = int(input("Enter the password : "))
    if password == correct_password:
        print("login successful !")
        success = True 
    else : 
        print("wrong password")
        attempts = attempts + 1
if success == False :
     print("account blocked")
