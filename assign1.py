#                                   -------------PROBLEM 1: Cyclic Substring Maximum Sum-----------------


# Logic
# I converted the cyclic string problem into a normal substring problem by concatenating the string with itself.
# Then I used sliding window to maintain only unique characters and tracked the maximum character-value sum.
# time complexity: O(n)
s = input().strip()

n = len(s)
# Make string circular
t = s + s
freq = {}
left = 0
current_sum = 0
max_sum = 0

for right in range(2 * n):
    ch = t[right]

    while ch in freq or (right - left + 1) > n:
        remove_char = t[left]

        del freq[remove_char]

        current_sum -= ord(remove_char) - ord("a") + 1

        left += 1

    freq[ch] = 1

    current_sum += ord(ch) - ord("a") + 1

    # Update answer
    max_sum = max(max_sum, current_sum)

print(max_sum)
