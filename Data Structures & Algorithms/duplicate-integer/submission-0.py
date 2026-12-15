class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_content = set()

        for num in nums:
            if num in nums_content:
                return True
            nums_content.add(num)

        return False