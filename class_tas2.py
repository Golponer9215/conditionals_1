score=int(input("Enter score: "))
if score > 400 and score >=10000000000:
	print("Invalid score")
elif score >=250 and score <=400:
	print("Eligible for Medcine")
elif score >= 200 and score <=249:
	print("Eligible for engineering and science")
elif score >=180 and score <=199:
	print("Education and social sciences")
else:
	print("not eligible for admisioon this year")
