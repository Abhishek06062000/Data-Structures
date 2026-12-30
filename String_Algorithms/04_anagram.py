s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print(False)

else:
    frequency = {}

    for ch in s1:
        frequency[ch] = frequency.get(ch, 0) + 1

    for ch in s2:
        frequency[ch] = frequency.get(ch, 0) - 1

    result = all(value == 0 for value in frequency.values())

    print(result)