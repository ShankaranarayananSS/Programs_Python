#Sum Of N Even Numbers

num = int(input("Enter number:"))

i=2
add=0
while(i<=num):
  add = add+i
  i=i+2

print("Sum of N even numbers = ",add)
