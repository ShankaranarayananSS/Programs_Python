#Compound Interest = P * (1 + r/100)**n

p = float(input("Enter Principle amount:"))
n = float(input("Enter No of years:"))
r = float(input("Enter Rate of Interest:"))

ci = p * (1 + r/100)**n
print(f"Compound Interest = {ci:.2f}")
