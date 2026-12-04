class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        index = 0
        result = 0
        for num in nums:
            if num != val:
                nums[index] = num
                index += 1
                result += 1
                
        return result