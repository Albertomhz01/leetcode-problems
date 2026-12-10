# Last updated: 12/9/2026, 7:42:46 PM
1class Solution:
2    def reverseWords(self, s: str) -> str:
3        if len(s) == 1:
4            return s
5        words = s.split()
6        words = words[::-1]
7        res = " ".join(words)
8        return res
9
10