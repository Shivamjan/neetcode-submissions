class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        gap = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in gap:
                return [gap[diff], i]
            gap[num] = i
        return [] 