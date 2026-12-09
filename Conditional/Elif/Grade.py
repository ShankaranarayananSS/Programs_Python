#Grade Classification

mark = int(input("Enter mark:"))

if(mark>=80 and mark<=100):
  print("Distinction")
elif(mark>=60 and mark<=79):
  print("First Class")
elif(mark>=40 and mark<=59):
  print("Second Class")
elif(mark>=0 and mark<=39):
  print("Fail")
else:
  print("Invalid Mark")
