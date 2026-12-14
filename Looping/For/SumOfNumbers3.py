#Sum of N Even Numbers

num = int(input("Enter number:"))

add=0
for i in range(2,num+1,2):
  add = add+i

print("Sum of N even numbers = ",add)
