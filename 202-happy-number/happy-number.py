class Solution:
    def isHappy(self, n: int) -> bool:
        if n == 1:
            return True

        seen = set()
        num = str(n)
        while 1:
            sum_squares = 0
            for digit in num:
                sum_squares += int(digit) ** 2
            
            if sum_squares == 1:
                return True
            if sum_squares in seen:
                return False

            seen.add(sum_squares)
            num = str(sum_squares)