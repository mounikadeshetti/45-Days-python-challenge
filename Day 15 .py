# NESTED LOOPS PRACTICE
for num1 in range(1,3) :
    for num2 in range(1,3) :
        print(num1,num2)
for i in range(1,4) :
    for m in range(1,5) :
        print(i,m)
# for nested loop 
for i in range(1,3) :
    for j in range(1,4) :
        print("i =" , i , "j =" , j)
for m in range(2,5) :
    for n in range(1,4) :
        print(m,n)
for i in range(1,3) :
    print("outer: " , i)
    for k in range(1,3) :
        print("inner: " , k)
# while nested loop 
num1 = 1
while num1 <= 2 :
    num2 = 1
    while num2 <= 2 :
        print(num1 , num2)
        num2 +=  1
    num1 += 1
i = 1
while i <=2 :
    print("outer" , i)
    j = 1
    while j <4 :
        print("inner" , j)
        j = j+1
    i = i+1
# using while and for loop 
i = 1
while i <4 :
    for j in range(1,3):
        print(i,j)
    i = i+1 
# printing tables
i = 2 
while i <= 3:
    print("Table :" , i)
    for j in range(1,4):
       
      print( i,"x",j , "=" , i*j)
    i = i+1 
# using for and while loop
for i in range(1,4) :
    j = 1
    while j<3:
        print(i,j)
        j=j+1

for table in range (2,4) :
    print()
    print("Table : " , table)
    num = 1 
    while num <4 :
        print(table , "x" ,  num , "=" , table*num)
        num = num+1
# patterns
for i in range(1,4) :
    for j in range(1,3) :
        print("*" , end = "")
    print()
for i in range(1,5) :
    for j in range(1 , i+1) :
        print("*" , end = "")
    print()
#nested loops with lists 
data = [[10,20] , [30,40] , [50,60]]
for num in data :
    for nums in num :
        print(nums)
students = [
    ["Ram", 85],
    ["Sita", 90],
    ["John", 78]
]
for marks in students :
    for names in marks :
        print(names , end = " ")
    print()
for i in range (1,5) :
    for j in range(1,i+1) :
        print("*" , end = "")
    print()
for table in range (5 , 8) :
    print("Table: " , table)
    for multiples in range(1 , 6) :
        print(table , "x" ,multiples , "=" , table*multiples)
    print()
for i in range(2) :
    for j in range (4) :
        print("*" , end = "")
    print()







