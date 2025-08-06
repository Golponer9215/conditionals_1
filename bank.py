#ONBOARD CUSTOMER
#WITHDRAW CASH
#ADD CASH
#TRANSFER
#CHANGE PIN

print("""
1.Onboard cstomer
2.Withdraw cash
3.Add cash
4.Transfer
5.Change Pin
""")
customers = []
automatic_id=1
user_input = int(input("Select an option: "))

if 1 <= user_input <= 5:
    if user_input == 1:
        user_name = input("Name: ")
        user_amount = float(input("Amount: "))
        user_pin = input("Pin: ")
        
        if len(user_pin) == 4:
            new_customer = {
                "name": user_name,
                "amount": user_amount,
                "pin": int(user_pin),
                 "id":automatic_id
            }
            automatic_id+=1
            customers.append(new_customer)
            print(customers)
        else:
            print("Incorrect pin length.")
       if user_input ==2:
             		
else:
    print("Invalid operation selection.")

