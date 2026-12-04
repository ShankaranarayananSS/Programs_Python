#Simple Interest = P * N * R / 100

p = float(input("Enter Principle amount:"))
n = float(input("Enter No of years:"))
r = float(input("Enter Rate of Interest:"))

si = p*n*r/100
print(f"Simple Interest = {si:.2f}")
