# Last updated: 12/9/2026, 10:52:15 AM
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        r = len(needle)
        
        for l in range(len(haystack)):
            if needle[:] == haystack[l:r]:
                return l
            if r == len(haystack):
                break
            r += 1
        return -1