def moving_sum(nums, k):
    """Return the sum of every window of k consecutive items."""
    return [sum(nums[i:i + k]) for i in range(len(nums) - k + 1)]
