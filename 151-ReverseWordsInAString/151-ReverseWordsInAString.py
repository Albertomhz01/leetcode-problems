# Last updated: 12/21/2026, 1:09:08 PM
class Solution:
    def reverseWords(self, s: str) -> str:
        if len(s) == 1:
            return s
        words = s.split()
        words = words[::-1]
        res = " ".join(words)
        return res

