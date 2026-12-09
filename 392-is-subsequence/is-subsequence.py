class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True
            
        if len(s) >= len(t):
            return False
        
        ps = 0
        for pt in range(len(t)):
            if ps == len(s):
                return True
                
            if t[pt] == s[ps]:
                ps += 1

        return True if ps == len(s) else False