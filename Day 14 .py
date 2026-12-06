for i in range(1,10) :
    if i == 7 :
        break 
    print(i)
for i in range(1 , 6) : 
    print(i)
    if i == 3 :
        break
        print(i)
# searching a number 
num = int(input("Enter a number : "))
for i in range(1 , 10) : 
    if i == num :
        break
print("NUMBER FOUND")
# continue loop 
for i in range(1 , 11) :
    if i == 5 :
        continue 
    print(i)
# while loop 
i = 1 
while i <= 10 :
    if i % 2 == 0 :
        i = i+1
        continue 
    print(i)
    i = i+1
for i in range(1 , 6) :
    if i == 3:
        pass 
    print(i)
i = 1 
while i <= 5 :
    if i == 3 :
        pass 
    print(i)
    i = i+1
for i in range (1 , 11) :
    if i == 6 :
        break 
    print(i)
print("loop stopped")
# odd number 
for i in range(1 , 11) :
    if i % 2 == 0 : 
        continue 
    print(i)
# pass 
i = 1
while i <= 5 :
    if i == 3:
        pass 
    print(i)
    i = i+1
for i in range(1 , 10) :
    if i == 3 :
        continue 
    if i == 8 :
        break 
    print(i)


      
    