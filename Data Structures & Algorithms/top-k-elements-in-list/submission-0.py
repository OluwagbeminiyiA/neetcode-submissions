class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frq = {}
        result = []

        for num in nums:
            frq[num] = frq.get(num, 0) + 1

        for key, value in sorted(frq.items(), key= lambda item: (-item[1], item[0]))[:k]:
            result.append(key)

        return result