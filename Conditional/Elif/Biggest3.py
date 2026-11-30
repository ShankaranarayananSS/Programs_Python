#Biggest of Three Numbers

n1 = int(input("Enter number-1:"))
n2 = int(input("Enter number-2:"))
n3 = int(input("Enter number-3:"))

if(n1==n2 and n1==n3):
  print("All three are same")
elif(n1>=n2 and n1>=n3):
  print(f"{n1} is bigger than {n2} and {n3}")
elif(n2>=n1 and n2>=n3):
  print(f"{n2} is bigger than {n1} and {n3}")
else:
  print(f"{n3} is bigger than {n1} and {n2}")
