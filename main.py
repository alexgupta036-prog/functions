def greetings():
    print("Welcom to lemoade stand")
    print("French lemomdae made just for you")
greetings()
price_cup = float(input("Enter the price per cup in dollars: "))
quantity = int(input("Enter the amount of cups: "))
def total(price_cup, quantity):
   total1 = quantity * price_cup 
   return total1
total_cost = total(price_cup, quantity)
rounded_total = round(total_cost, 2)
print(f"Total cost {rounded_total} ")
amount_paid = float(input("Enter the amount paid by customer: "))
def change(paid_amount, total_amount):
    real_amount = amount_paid - rounded_total
    return real_amount
change_due = change(amount_paid, total)
rounded_change = round(change_due, 2)
def thank_you(cups):
    if cups >= 5:
        return("WOW big order thank you so much for the support")
    else:
        print("Thank you for your support")
closing_message = thank_you(quantity)
print("Lemoade stand recived")
print(f"Price per cup is {price_cup}")
print(f"Number of cups sold is {quantity}, ")
print(f"total cost is {rounded_total}")
print(f"Amount paid is {amount_paid}")
print(f"Change due is {rounded_change}")
print(closing_message)