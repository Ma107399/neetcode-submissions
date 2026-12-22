class Solution:
    def mergeSortedArray(self, leftArr, rightArr):
        i, j = 0, 0
        m, n = len(leftArr), len(rightArr)
        result = []

        while i < m and j < n:
            if leftArr[i] <= rightArr[j]:
                result.append(leftArr[i])
                i += 1
            else:
                result.append(rightArr[j])
                j += 1

        # after the loop: one side is finished, copy what's left of the other
        while i < m:
            result.append(leftArr[i])
            i += 1
        while j < n:
            result.append(rightArr[j])
            j += 1

        return result

    def sortArray(self, nums: list[int]) -> list[int]:
        if len(nums) <= 1:
            return nums

        mid = len(nums) // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])
        return self.mergeSortedArray(left, right)