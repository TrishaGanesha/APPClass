
def missingNumber(nums):
    """Finds missing number in range [0, n] using sum formula."""
    print("--- 11. Missing Number ---")
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)

print(missingNumber([1,0,3]))