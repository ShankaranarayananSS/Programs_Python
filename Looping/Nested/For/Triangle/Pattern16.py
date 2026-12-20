'''
2
4  6
8  10  12
'''

k=2
for i in range(3):
  for j in range(i+1):
    print(k,end="\t")
    k+=2
  print()
