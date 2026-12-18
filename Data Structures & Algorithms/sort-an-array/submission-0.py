class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        result = self.mergeSort(nums)
        return result
    

    def mergeSort(self, arr: List[int]):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        low = arr[:mid]
        high = arr[mid:]

        sortedLeft = self.mergeSort(low)
        sortedRight = self.mergeSort(high)

        return self.merge(sortedLeft, sortedRight)

    
    def merge(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
            
        result.extend(left[i:])
        result.extend(right[j:])

        return result