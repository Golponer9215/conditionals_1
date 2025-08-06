'''
bal=10000
amount=int(input("Enter amount: "))
if amount==1000 or amount ==2000 or amount==3000 or amount==4000 or amount==5000 or amount==6000 or amount==7000 or amount==8000 or amount==9000 or amount==10000 :
	print("sucessful")

elif amount >10000:
	print("Insuficient funds")
else:
	print("Invalid transaction")
'''
'''
bal = 10000

allow_amounts = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]

amount = int(input("Enter amount: "))

if amount % 1000 == 0:
    if amount in allow_amounts:
        if amount > bal:
            print("Insufficient funds")
        else:
            bal -= amount 
            print("Successful")
            print(" balance:", bal)
    else:
        print("Invalid amount")
else:
    print("Incorrect input")

'''

bal = 10000
amount = int(input("Enter amount: "))

if amount % 1000 == 0:
    if amount in allow_amounts:
        if amount > bal:
            print("Insufficient funds")
        else:
            bal -= amount
            print("Successful")
            print("Remaining balance:", bal)
    else:
        print("Invalid amount")
else:
    print("Incorrect input")


