#Sum of N Odd Numbers

num = int(input("Enter number:"))

add=0
for i in range(1,num+1,2):
  add = add+i
  
print("Sum of N odd numbers = ",add)
