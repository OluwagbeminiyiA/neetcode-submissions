class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        end = -1
        for num in nums2:
            nums1[end] = num
            end -= 1
        
        nums1.sort()



