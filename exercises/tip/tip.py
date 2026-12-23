def dollars_to_float(amount):
    amount = float(amount.replace("$", ""))
    return amount

def percentage_to_float(percentage):
    percentage = float(percentage.replace("%", ""))/100
    return percentage

meal = dollars_to_float(input("How much was the meal?"))
percentage = percentage_to_float(input("What percentage would you like to tip?"))

tip = meal * percentage
print (f"Leave ${tip:.2f}")

