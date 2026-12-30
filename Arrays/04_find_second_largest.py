nums = [10, 25, 5, 40, 15]
first=nums[0]
second=nums[1]
for n in nums:
    if n>first:
        second=first
        first=n
    elif n>second and n!=first:
        second=n
        

print("Second Largest :",second)  
