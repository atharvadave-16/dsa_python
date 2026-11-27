nums = [1,2,3,4,6]

n = len(nums)
a = (n*(n + 1))/2 
b = sum(nums)   
print(a - b)

#bit manipulation solution

n = len(nums)
a = 0
for i  in range(0,n):
 a ^= i
 a ^= nums[i]
a^= n
print(a)    