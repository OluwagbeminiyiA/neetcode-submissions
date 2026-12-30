class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        indices = {}

        for i in range(len(nums)):
            if nums[i] in indices and i - indices[nums[i]] <= k:
                return True
            indices[nums[i]] = i
        
        return False