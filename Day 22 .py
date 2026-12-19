marks = {
    "Mounika": 85,
    "Ravi": 72,
    "Priya": 91,
    "Anil": 65,
    "Sneha": 88
}
# printing all names 
print(marks.keys())
# printing all values
print(marks.values())
# total marks 
total = 0 
for i in marks.values() :
    total = total+i
print("TOTAL: " , total)
# average marks 
average = total / 5 
print(average)
# printing who scored highest marks 
print(max(marks , key = marks.get))
# printing length of values
total =0 
for mark in marks.values() :
    if mark > 80:
        total = total + 1
    
print(total)


# printing key and values using loop
for key , values in marks.items() : 
    print(key , values)

# logic question 2 
products = {
    "laptop": 55000,
    "mouse": 800,
    "keyboard": 1500,
    "headphones": 2500
}
cart = dict()
another = "yes"
while another == "yes" : 

    product = input("Enter product name: ").lower()
    quantity = int(input("Enter quantity: "))
    if product  in products and quantity > 0 :
        cart[product] = quantity
        print("PRODUCT ADDED TO CART") 
    else :
        print("Product is not available")
    another = input("Do you want to shop another product(yes/no): ").lower()


# total bill calculating 
total = 0 
for product in cart :
    price = products[product]
    quantity = cart[product]
    bill = price*quantity
    total = bill + total
print("Final bill : " , total)
print("Your cart:", cart)

# logic question 3 
students = [
    {"name": "Mounika", "marks": [85, 90, 78]},
    {"name": "Ravi", "marks": [45, 55, 40]},
    {"name": "Priya", "marks": [95, 92, 98]},
    {"name": "Anil", "marks": [30, 35, 25]},
    {"name": "Sneha", "marks": [70, 65, 80]}
]
for names in students :
    print(names["name"])
# calculating total marks 
for names in students :
    print(sum(names["marks"]))
    


    
