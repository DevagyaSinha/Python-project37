
# Binary Streak Tracker

# 1. Count Consecutive 1s
arr = [1, 1, 0, 1, 1, 1, 0, 1]

count = 0
best = 0

for num in arr:
    if num == 1:
        count += 1
        best = max(best, count)
    else:
        count = 0

print("Longest Binary Streak:", best)


# 2. Move Zeros to the End
arr = [0, 1, 0, 3, 12, 0, 5]

slow = 0

for fast in range(len(arr)):
    if arr[fast] != 0:
        arr[slow], arr[fast] = arr[fast], arr[slow]
        slow += 1

print("Array After Moving Zeros:", arr)
