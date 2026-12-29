class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        nums_copy = nums[:]

        if k != 0:
            for i in range(len(nums)):
                write = (i + k) % len(nums)
                nums[write] = nums_copy[i]
        
        
