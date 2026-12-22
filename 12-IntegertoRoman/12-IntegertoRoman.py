# Last updated: 12/21/2026, 11:23:30 PM
1class Solution:
2    def intToRoman(self, num: int) -> str:
3        symList = [["I", 1], ["IV", 4], ["V", 5], ["IX", 9],
4                    ["X", 10], ["XL", 40], ["L", 50], ["XC", 90],
5                    ["C", 100], ["CD", 400], ["D", 500], ["CM", 900],
6                    ["M", 1000]]
7
8        # symList = {"I": 1, "IV": 4, "V": 5, "IX": 9, "X": 10, "XL": 40,
9        #             "XC": 90, "C": 100, "CD": 400, "D": 500, "CM": 900,
10        #             "M": 1000}
11
12        res = ""
13
14        for val in symList[::-1]:
15            div = num // val[1]
16            if div != 0:
17                res += val[0] * div
18            num = num % val[1]
19            if num == 0:
20                return res
21        return res
22                