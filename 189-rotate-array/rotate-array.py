class Solution:
    def reverse(self, nums, start, finish):
        while start <= finish:
            temp = nums[start]
            nums[start] = nums[finish]
            nums[finish] = temp
            start += 1
            finish -= 1
        return nums

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k %= len(nums)
        nums = self.reverse(nums, 0, len(nums)-1 - k)
        nums = self.reverse(nums, len(nums)-k, len(nums)-1)
        nums = self.reverse(nums, 0, len(nums)-1)
