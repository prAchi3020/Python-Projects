b=float(input("What is the amount of bill?\n"))
p=int(input("how many people?\n"))
t=int(input("What is the tip percentage ?\n"))
tipPercent=t/100
tipAmount=b*tipPercent
totalBill=b+tipAmount
billPerPerson=totalBill/p

print(billPerPerson)
print(round(billPerPerson,2))
