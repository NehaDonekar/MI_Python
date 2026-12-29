from functools import reduce
nums=[2,3,4,5]
min=reduce( lambda x,y:y if x>y else x,nums)
print(min)