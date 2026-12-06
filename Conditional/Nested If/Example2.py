age = int(input("Enter age:"))

if(age>=18 and age<=60):
  print("Eligible age for driving license")
else:
  if(age<18):
    print("Under age")
  else:
    print("Over age")
