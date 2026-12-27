class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        nums_copy = nums[:]

        seen = set()
        write = 0

        for i in range(len(nums_copy)):
            if nums_copy[i] not in seen:
                nums[write] = nums_copy[i]
                seen.add(nums_copy[i])
                write += 1

        
        return len(seen)
