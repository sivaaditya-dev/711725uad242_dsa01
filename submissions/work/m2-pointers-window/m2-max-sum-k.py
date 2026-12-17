def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best = max(best, window_sum)
    return best


print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))  # Output: 9  (from [5, 1, 3])
print(max_sum_subarray([2, 3, 4, 1, 5], 2))     # Output: 7  (from [3, 4])
