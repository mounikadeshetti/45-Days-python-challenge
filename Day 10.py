# MINI PROJECT 1
#  MARKS AND GRADE CALCULATOR
Name = input("Enter Student name: ")
Maths = float(input("Enter marks in maths: "))
DataScience = float(input("Enter marks in DataSciencee: "))
Statistics = float(input("Enter marks in Statistics: "))
TOTAL = Maths + DataScience + Statistics 
Percentage = TOTAL/300*100

print("\n__________STUDENT RESULT___________")

print("STUDENT NAME: " , Name)
print("MARKS IN MATHS: " , Maths)
print("MARKS IN DATASCIENCE: " , DataScience)
print("MARKS IN STATISTICS: " , Statistics)
print("TOTAL MARKS: " , TOTAL)
print("PERCENTAGE: " , Percentage , "%")
if TOTAL >= 250:
    print("GRADE: " , "A")
elif TOTAL >= 200:
    print("GRADE: " , "B")
elif TOTAL >= 150 :
    print("GRADE: " , "C")
else:
    print("GRADE: " ,"FAIL")

# MINI PROJECT 2 
# UREA BAG BOOKING
print("==========FARMER UREA BOOKING===========") 

Name = input("Enter farmer's name: ")
Number = (input("Enter phone number: "))
Village = input("Enter village name: ")
Urea_bags = int(input("Enter number of urea bags: "))
Urea_bag_price = 900
Total_price = Urea_bags*Urea_bag_price
if Urea_bags <1 :
    print("INVALID QUANTITY")
elif Urea_bags>15 :
    print("UREA BAGS UNAVAILABLE")
else:
    print("BOOKING SUCCESSFUL")

    print("==========BOOKING STATUS==========")
    print("Farmer's_Name: " , Name)
    print("Number of bags: " , Urea_bags)
    print("Phone_Number: " , Number)
    print("Village: " , Village)
    print("price per bag: " , Urea_bag_price)
    print("Price: " , Total_price)



