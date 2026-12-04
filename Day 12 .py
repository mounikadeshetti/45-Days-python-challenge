# FOR LOOP
for numbers in range(10):
    print(numbers)
for i in range(5):
    print("Python Developer")
for count in range(15) :
    print(count)
for i in range(7):
    print("Good Morning")
# RANGE(START , STOP)
for i in range(10 , 21) :
    print(i)
for i in range (1,7) :
    print("Welcome Mounika")
# EVEN NUMBERS 
for i in range(2 , 21 , 2) :
    print(i)
for i in range(15 , 4 , -1) :
    print(i)
name = "Developer"
for i in name :
    print(i)
name = "Programming"
counter = 0 
for i in name :
    if i == "o" :
        counter = counter+1
print(counter)
# FOR LOOP USING LISTS
languages = ["python" , "Java" , "SQL" , "HTML" , "CSS"]
for i in languages :
    print(i)
numbers = [10 , 20 , 30 , 40 , 50]
for i in range(len(numbers)) :
    print(numbers[i])

fruits = ["Apple", "Banana", "Mango"]
for i in range(len(fruits)):
    print(fruits[i])
for i in range(5):
    print(i)
for i in range(2 , 31 , 2):
    print(i)
# SUM OF NUMBERs
total = 0
for i in range(1,11) :
    total = total+i
print("sum :" , total)
# CHECKING VOWELS
word = "Programming"
vowels = "aeiou"
counter = 0 
for vowel in word:
    if vowel.lower() in vowels:
        counter = counter+1
print("number of vowels:" , counter)
# LARGEST OF NUMBERS
numbers = [10,50,90,20]
largest = 10
for i in numbers:
    if i>largest:
        largest = i
print(largest)

    
