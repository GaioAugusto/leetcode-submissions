class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        while l <= r:
            m = (l + r) // 2
            m_sq = m * m
            if m_sq == x:
                return m
            elif m_sq > x: 
                r = m - 1
            else:
                l = m + 1
        return r