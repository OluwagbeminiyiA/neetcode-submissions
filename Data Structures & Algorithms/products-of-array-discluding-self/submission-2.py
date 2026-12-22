class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        prod = 1

        for num in nums:
            if num != 0:
                prod *= num

        for num in nums:
            if num == 0:
                zero_count += 1

        res = [0] * len(nums)

        if zero_count > 1:
            return res
        elif zero_count == 1:
            for i in range(len(nums)):
                if nums[i] == 0:
                    res[i] = prod
            return res
        else:
            for i in range(len(nums)):
                res[i] = prod // nums[i]
            
            return res
