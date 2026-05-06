#                                   -------------PROBLEM 2: Array Transformation Cost Minimization-----------------

# A[i] = A[i] + K
# A[i] = A[i] - K
# Logic-Choosed one target value and converted all numbers to it.
# time complexity: O(n log n)
n = int(input())

arr = list(map(int, input().split()))

k = int(input())

# Check if transformation is possible
remainder = arr[0] % k

for num in arr:
    if num % k != remainder:
        print(-1)
        exit()

# SortING array
arr.sort()

# Median element
target = arr[n // 2]

operations = 0

# Count operations
for num in arr:
    operations += abs(num - target) // k

print(operations)
