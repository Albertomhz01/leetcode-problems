# Last updated: 12/9/2026, 10:52:12 AM
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.rstrip()
        res = list()
        for word in s[::-1]:
            if word == " ":
                break
            else:
                print(word)
                res.append(word)
        return len(res)
