#Biggest of Two Numbers

n1 = int(input("Enter number-1:"))
n2 = int(input("Enter number-2:"))

if(n1>n2):
  print(f"{n1} is bigger than {n2}")
elif(n1<n2):
  print(f"{n2} is bigger than {n1}")
else:
  print("Both are same")
