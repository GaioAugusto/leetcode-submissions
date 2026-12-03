# 1,2,3,4,5,6,7

class Solution:
    def search(self, target, arr):
        l,r = 0, len(arr)-1
        while l <= r:
            mid = (l+r)//2
            if arr[mid] == target:
                return True
            elif arr[mid] > target:
                r = mid-1
            else:
                l = mid+1
        return False

    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        # A[T] - A[i] + B[j] = B[T] - B[j] + A[i]
        # A[T] + 2*B[j] = B[T] + 2*A[i]
        # B[j] = ( B[T] - A[T] + 2*A[i] ) / 2
        aliceTotal, bobTotal = sum(aliceSizes), sum(bobSizes)

        bobSizes.sort()

        for aliceAmount in aliceSizes:
            target = (bobTotal - aliceTotal + 2*aliceAmount) // 2
            # Binary search here
            if self.search(target, bobSizes):
                return [aliceAmount, target]
        
        return -1