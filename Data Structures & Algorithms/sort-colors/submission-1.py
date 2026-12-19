class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        self.countingSort(nums)
        
    def countingSort(self, arr):
        max_value = max(arr)
        count = [0] * (max_value+1)


        while len(arr) > 0:
            num = arr.pop(0)
            count[num] += 1

        for i in range(len(count)):
            while count[i] > 0:
                arr.append(i)
                count[i] -= 1
        
        return arr