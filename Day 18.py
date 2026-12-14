# lists 
products = ["cooler" , "fridge" , "TV" , "Washing machine" ]
print(products)
student_details = ["mounika" , 19 , 92.6 , True]
print(student_details)
# positive indexing
languages = ["python" , "SQL" , "Java" , "Java script" , "C" , "HTML"]
print(languages[0])
print(languages[2])
print(languages[-1])
names = ["MOUNIKA" , "SHIVANI" , "VAISHNAVI" , "ANKITHA" , "ASHWINI"]
print(names[1])
print(names[-2])
# negative indexing
numbers = [1,2,3,4,5,6]
print(numbers[-1])
print(numbers[-2])
print(numbers[-6])

# slicing
nums = [10,20,30,40,50,60,70,80]
print(nums[0:4])
print(nums[2:6])
print(nums[5:])
languages = ["python" , "SQL" , "Java" , "Java script" , "C" , "HTML"]
print(languages[::2])
print(languages[::-1])
print(languages[-5:-2])
fruits = ["apple","cherry","banana","orange","mango", "grapes", "papaya"]
print(fruits[0:3])
print(fruits[-3:])
print(fruits[::-1])
subjects = ["Python", "Java", "C", "SQL", "HTML"]
subjects[1] = "Javascript"
subjects[-1] = "CSS"
print(subjects)
marks = [65, 70, 80, 85, 90]
marks[1:3] = [20,30]
print(marks)
subjects = ["Python", "Java", "C", "SQL", "HTML"]
for i in subjects :
    print(i)
nums = [10, 20, 30, 40, 50]
for i in range(len(nums)) :
    print(nums[i]**2)
nums = [2,3,4,5,6]
num = 1
for i in nums :
    
    num = i*num 
print(num)
#nested lists 
students = [["Mounika" , 100],["Ankitha" , 99] , ["Ashwini" , 98]]
print(students[0][0],students[2][1])
numbers = [
    [10, 20],
    [30, 40],
    [50, 60]
]
print(numbers[1][1])
numbers[2][1] = 100
print(numbers)


