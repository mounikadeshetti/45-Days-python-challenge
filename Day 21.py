# logic question 1 
batch_a = set(["Python", "Java", "Python", "SQL", "Java"])
batch_b = set(["C++", "Python", "SQL", "C++"])
batch_c = set(["Java", "AI", "Python", "AI"])
new_batch = batch_a|batch_b|batch_c
print("courses of batch a: " , len(new_batch))
print("new batch: " , new_batch)
print("batch a : " , batch_a)
diff = batch_c-batch_b
print(diff)

# logic question 2 
python_workshop = {"Mounika", "Ravi", "Priya", "Anil", "Sneha"}
ai_workshop = {"Priya", "Anil", "Kiran", "Mounika"}
web_workshop = {"Ravi", "Sneha", "Kiran", "Arjun"}

# students who registerred for all threee workshops 
all_three = python_workshop&ai_workshop&web_workshop
print("students in all workshops : " , all_three)


# python or ai but not both
pytho_or_ai = python_workshop^ai_workshop
print("python or ai but not both: " , pytho_or_ai)

# all uniques students across all workshops 
unique_students = python_workshop|ai_workshop|web_workshop
print("unique students: " , unique_students)

# students registered for exactly one workshop
only_python = python_workshop - (ai_workshop|web_workshop)
only_ai = ai_workshop-(python_workshop|web_workshop)
only_web = web_workshop-(python_workshop|ai_workshop)
exactly_one = only_python|only_ai|only_web
print(exactly_one)

# 5. Python and Web, but not AI
python_web_only = (python_workshop & web_workshop) - ai_workshop
print("Python and Web but not AI:", python_web_only)

# logic question 3
electronics = {"Mounika", "Ravi", "Priya", "Kiran", "Anil"}
clothing = {"Priya", "Sneha", "Ravi", "Arjun", "Mounika"}
groceries = {"Kiran", "Anil", "Sneha", "Mounika"}

# who purchased from 2 categories
electronics_clothing = (electronics&clothing)-groceries
electronics_groceries = (electronics&groceries)-clothing 
clothing_groceries = (clothing&groceries)-electronics
result = electronics_clothing|electronics_groceries|clothing_groceries
print(result)

# purchase from only electronics and groceries 
print("electronics_groceries: " , electronics_groceries)

#who purchased atleat one category 
one_category = electronics|clothing|groceries
print(one_category)

# purchased from clothing but not electronics 
clothing_only = clothing - electronics
print(clothing_only)

# purchased from clothing and electronics expect groceries 
clothing_electronics_only = (clothing & electronics) - groceries
print(clothing_electronics_only)

python_developers = {"Mounika", "Ravi", "Priya", "Anil", "Sneha"}
java_developers = {"Ravi", "Kiran", "Priya", "Arjun"}
sql_experts = {"Mounika", "Priya", "Kiran", "Sneha", "Arjun"}

# who know all three skills
all_skills = python_developers&java_developers&sql_experts
print(all_skills)

# logic question 4 
# University Student Activity Analysis
coding_club = {"Mounika", "Ravi", "Priya", "Anil", "Sneha"}
sports_club = {"Ravi", "Kiran", "Priya", "Arjun", "Sneha"}
music_club = {"Mounika", "Kiran", "Anil", "Sneha", "Arjun"}
# who participates in one club 
print("Students who participates in oneclub: " , coding_club^sports_club^music_club)



 


