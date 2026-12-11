class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        seen = {}
        for i  in range(n):
            k = target - nums[i]
            if k in seen:
                return [seen[k], i]
            seen[nums[i]] = i
        return []

        