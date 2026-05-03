try:
    amount = int(input("enter amount:"))
    balance =5000
    if amount > balance:
        print("insufficient balance")
    else:
        print("transaction successful")
except ValueError:
    print("pleease enter a valid amount")

