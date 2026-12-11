# string slicing 
name = "PROGRAMMING"
print(name[0:3])
name = "DEVELOPER"
result = name[2:7]
print(result)
# neg slicing 
name = "DEVELOPER"
print(name[-1:-5:-1])
name = 'computer'
print(name[-5:-2])
name = "DEVELOPER"
print(name[-1:-5:-1])
name = "ARTIFICIALINTELLIGENCE"
print(name[::2])
name = "PYTHONPROGRAMMING"
print(name[6:13])
# rreversing a string 
name = "GENERATION"
print(name[::-1])
language = "Data Science"
reversed_string = language[::-1]
print("REVERSED STRING: " , reversed_string)
print( "ORIGINAL STRING: " , language )
# string methods 
program = "python programming"
print(program.upper())
name = "  hello  world  "
print(name.strip())
name = "pYtHoN pRoGrAmMiNg"
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.swapcase())
name = "mOUNIKA dEShETTI"
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.swapcase())
#find 
name = "python programming"
print(name.find("programming"))
print(name.find("o"))
print(name.find("z"))
# index
name = "developer"
print(name.index("e"))
print(name.index("per"))
sub = "Python123"
print(sub.isalpha())
print(sub.isalnum())
print(sub.isdigit())
print(sub.isspace())
name = "mounika"
year = "2026"
greeting = "Hello123"
space = "   "
print(name.isalpha())
print(year.isdigit())
print(greeting.isalnum())
print(space.isspace())
# using strips 
name = "   Mounika Python   "
print(name.strip())
print(name.lstrip())
print(name.rstrip())
name = "   Hello World   "
print("Clean_text: " , name.strip())
print("Original: " , name)
# replace method
sentence = "I love Java programming"
print(sentence.replace("Java" , "python"))
word = "banana"
print(word.replace("a" , "o" , 2))
# split methos
sentence = "Python is very easy"
result = sentence.split()
print(result)
words = ["Mounika", "is", "learning", "Python"]
print("-".join(words))
# using count
word = "programming"
result = word.count("m")
result1 = word.count("g")
result2 = word.count("r")
print(result)
print(result1)
print(result2)
sentence = "Python is easy and Python is powerful"
result = sentence.count("Python")
result1 = sentence.count("Python" , 0 , 15)
print(result)
print(result1)


