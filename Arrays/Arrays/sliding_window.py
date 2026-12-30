arr = [2, 1, 5, 1, 3, 2]

k = 3

window_sum = sum(arr[:k])
max_sum = window_sum

for i in range(k, len(arr)):
    window_sum += arr[i] - arr[i - k]
    max_sum = max(max_sum, window_sum)

print("Array:", arr)
print("Window Size:", k)
print("Maximum Sum:", max_sum)
