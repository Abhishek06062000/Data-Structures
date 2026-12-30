nums = [-10, -25, -5, -40, -15]
first=float('inf')
second=float('inf')
for n in nums:
    if n<first:
        second=first
        first=n
    elif n<second and n!=first:
        second=n
        
print("Second Smallest :",second)  
