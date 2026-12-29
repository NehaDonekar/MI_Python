from functools import reduce
nums=[2,3,4,5]
max=reduce( lambda x,y:x if x>y else y ,nums)
print(max)