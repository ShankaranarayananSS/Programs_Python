'''
1
3  5
7  9  11
'''

k=1
for i in range(3):
  for j in range(i+1):
    print(k,end="\t")
    k+=2
  print()
