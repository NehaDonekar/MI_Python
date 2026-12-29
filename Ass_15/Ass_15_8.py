from functools import reduce
nums=[2,3,4,5,8,9,15]
min=list(filter( lambda x: x%3==0 and x%5==0  ,nums))
print(min)