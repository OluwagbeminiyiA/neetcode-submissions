class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        set_ = sorted(set(nums))

        nums[:len(set_)] = set_

        return len(set_)
