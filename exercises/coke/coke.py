amount_due = 50

while amount_due > 0:
    amount_paid = int(input("Insert a coin (25,10 or 5): "))
    
    if amount_paid not in (25,10,5):
        print("Invalid coin")

    else:
        amount_due = amount_due - amount_paid
        print("Amount due:", amount_due)

    if amount_due < 0:
        print("Change owed:", -amount_due)
