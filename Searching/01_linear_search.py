nums = [10, 20, 30, 40, 50]
target = 30

result = -1

for i in range(len(nums)):
    if nums[i] == target:
        result = i
        break

print(result)