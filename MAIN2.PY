units = int(input("please enter the units consumed"))
if (units<=50):
    amount = units*2.60
    surcharge = 20
elif (units <=100 ):
    amount = 130 +((units-50)*3.25)
    surcharge = 30
else:
    amount = 130 + 162.50 + ((units-100)*3.25)
    surcharge = 40

total = amount + surcharge
print("your bill is", total)