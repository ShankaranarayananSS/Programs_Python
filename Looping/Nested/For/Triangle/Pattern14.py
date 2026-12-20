'''
1
2  3
4  5  6
'''

k=1
for i in range(3):
  for j in range(i+1):
    print(k,end="\t")
    k+=1
  print()
