arr = [10, 20, 30, 40, 50]

diff = [0] * len(arr)

diff[0] = arr[0]

for i in range(1, len(arr)):
    diff[i] = arr[i] - arr[i - 1]

left = 1
right = 3
value = 5

diff[left] += value

if right + 1 < len(diff):
    diff[right + 1] -= value

result = [0] * len(arr)

result[0] = diff[0]

for i in range(1, len(diff)):
    result[i] = result[i - 1] + diff[i]

print("Original Array:", arr)
print("Updated Array:", result)
