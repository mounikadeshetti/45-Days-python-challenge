# fixed shopping bill calculator
# logic question 1 
def calculate_bill (*prices, discount = 0) :
    total = sum(prices) - discount
    print(total)
     
calculate_bill(100, 200, 300)        
calculate_bill(100, 200, 300, 400)    
calculate_bill(100, 200, 300, discount=50) 

# Smart Food Delivery Bill Calculator 🍕

def calculate_order(name, *prices, delivery_charge=40):
    food_total = sum(prices)
    final_bill = food_total + delivery_charge

    print("Customer Name:", name)
    print("Food Total:", food_total)
    print("Delivery Charge:", delivery_charge)
    print("Final Bill:", final_bill)


calculate_order("Mounika", 150, 200, 100)

calculate_order("Ravi", 250, 300, 150, delivery_charge=20)

#Smart Grocery Checkout System
# logic question 3 
def checkout(name , *prices , discount = 0 , delivery_charge = 30) :
    total = sum(prices)- discount
    final = total + delivery_charge
    print("NAME: " , name)
    print("DISCOUNT" , discount)
    print("DELIVERY CHARGE : " , delivery_charge)
    print(final)
checkout("mounika" , 30 , 50 , 80 , 250 , 255 , 425 , discount = 100 )
checkout("vaishnavi" , 350 , 280 , 40 , 30 , delivery_charge = 50)