#CONTROL STRUCTURES/ FLOWS
#There is basically one control structure in python
if 1:    #if the condition is true it will run but if its false 
    print("name")


password= 2525

if password ==2525:
      print("Correct password")
if password!=2525:
      print("Incorrect password")



'''
18 t0 25 = regular
26 to 35 = VIP
36 to 40 = VVIP
'''
age = int(input("Enter age:"))
if age >=18 and age <=25:
        print("Regular")
if age >=26 and age <=35:
	print("VIP")    
if age >=36 and age <= 40:
	print("VVIP")
else:
	print("YOU ARE NOT ELIGEBLE")
