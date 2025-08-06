history=[]
amount=float(input("Enter ammount: "))
if amount > 50000:
  history.append(	print(amount-(amount*20/100)))
elif amount >=30000 and amount <=50000:
	print(amount-(amount*10/100))
elif amount  >=10000 and amount <=30000:
	print(amount-(amount*5/100))
else:
	print("no discount")
print(history)
