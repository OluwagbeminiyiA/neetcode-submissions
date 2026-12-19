class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        self.quicksort(nums)
    
    def partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i+1


    def quicksort(self, arr, low=0, high=None):
        if high is None:
            high = len(arr) -1

        if low < high:
            pivot_index = self.partition(arr, low, high)
            self.quicksort(arr, low, pivot_index-1)
            self.quicksort(arr, pivot_index+1, high)

        
