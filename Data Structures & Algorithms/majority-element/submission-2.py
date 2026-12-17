class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {}

        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        print(counter)
        for key, val in sorted(counter.items(), key=lambda item: (-item[1], item[0])):
            return key