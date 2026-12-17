def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:  # <-- Check first
            return True
        seen.add(num)    # <-- Then add
    return False


print(contains_duplicate([1, 2, 3]))  # Output: False
print(contains_duplicate([1, 2, 1]))  # Output: True
