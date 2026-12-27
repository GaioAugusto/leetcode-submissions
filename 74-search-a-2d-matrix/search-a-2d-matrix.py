class Solution:
    def binary_search(self, nums: list[int], target: int):
        if len(nums) == 1:
            return nums[0] == target

        l,r = 0, len(nums) - 1
        while l <= r:
            mid = (l+r) // 2
            if target == nums[mid]:
                return True
            elif target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1

        return False

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if len(matrix) == 1:
            return self.binary_search(matrix[0], target)

        top, bottom = 0, len(matrix) - 1

        while top <= bottom:
            mid = (top + bottom) // 2

            # Found the row
            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                return self.binary_search(matrix[mid], target)

            elif target < matrix[mid][0]:
                bottom = mid - 1
            else:
                top = mid + 1

        return False