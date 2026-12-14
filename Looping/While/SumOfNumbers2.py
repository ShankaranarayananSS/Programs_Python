#Sum Of N Odd Numbers

num = int(input("Enter number:"))

i=1
add=0
while(i<=num):
  add = add+i
  i=i+2

print("Sum of N odd numbers = ",add)
