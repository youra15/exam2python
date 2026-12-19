def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    return [max(nums[i:i+k]) for i in range(len(nums)-k+1)] if 0 < k <= len(nums) else []
