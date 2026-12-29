class Solution:
    def counting_sort(self, nums: list[int]) -> list[int]:
        count = [0] * 1001
        for num in nums:
            count[num] += 1

        # index = 0
        # for i in range(1000):
        #     while count[i]:
        #         count[i] -= 1
        #         nums[index] = i
        #         index += 1
        
        return count

    def hIndex(self, citations: list[int]) -> int:
        count = self.counting_sort(citations)

        papers = 0
        for i in range(len(count)-1, -1, -1):
            papers += count[i]
            if papers >= i:
                return i
