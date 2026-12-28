class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()

        res = []

        for i in range(len(nums)):
            a = nums[i]

            if i > 0 and a == nums[i-1]:
                continue

            for j in range(i + 1, len(nums)):
                b = nums[j]

                if j > i + 1 and b == nums[j - 1]:
                    continue

                l, r = j + 1, len(nums) - 1

                while l < r:
                    foursum = a + b + nums[l] + nums[r]

                    if foursum > target:
                        r -= 1
                    
                    elif foursum < target:
                        l += 1

                    else:
                        output = [a, b, nums[l], nums[r]]
                        res.append(output)
                        l += 1
                        r -= 1

                        while l < r and nums[l] == nums[l-1]:
                            l += 1

                        while l < r and nums[r] == nums[r+1]:
                            r -= 1

        return res