arr = [2, 4, 6, 8, 10]

prefix = [0] * len(arr)

prefix[0] = arr[0]

for i in range(1, len(arr)):
    prefix[i] = prefix[i - 1] + arr[i]

print("Original Array:", arr)
print("Prefix Sum:", prefix)

left = 1
right = 3

result = prefix[right] - prefix[left - 1]

print("Range Sum:", result)
