stack = []

# Push elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# Pop element
removed = stack.pop()
print("Removed element:", removed)

# Peek operation
print("Top element:", stack[-1])

# Check empty
print("Is stack empty?", len(stack) == 0)

print("Final Stack:", stack)