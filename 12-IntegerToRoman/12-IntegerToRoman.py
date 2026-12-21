# Last updated: 12/21/2026, 1:09:21 PM
class Solution:
    def intToRoman(self, num: int) -> str:
        symList = [["I", 1], ["IV", 4], ["V", 5], ["IX", 9],
                    ["X", 10], ["XL", 40], ["L", 50], ["XC", 90],
                    ["C", 100], ["CD", 400], ["D", 500], ["CM", 900],
                    ["M", 1000]]

        # symList = {"I": 1, "IV": 4, "V": 5, "IX": 9, "X": 10, "XL": 40,
        #             "XC": 90, "C": 100, "CD": 400, "D": 500, "CM": 900,
        #             "M": 1000}

        res = ""

        for val in symList[::-1]:
            div = num // val[1]
            if div != 0:
                res += val[0] * div
            num = num % val[1]
        return res
                