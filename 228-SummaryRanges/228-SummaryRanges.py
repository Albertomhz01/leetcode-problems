# Last updated: 12/22/2026, 3:44:32 PM
1class Solution:
2    def summaryRanges(self, nums: list[int]) -> list[str]:
3        if not nums:
4            return []
5        
6        l = nums[0]
7        r = nums[0]
8        idx = 0
9
10        res = list()
11
12        while idx < len(nums):
13            if r != nums[idx]:
14                if l == r-1:
15                    res.append(f"{l}")
16                else:
17                    res.append(f"{l}->{r-1}")
18                l = nums[idx]
19                r = nums[idx]
20            r += 1
21            idx += 1
22
23        if l == r-1:
24            res.append(f"{l}")
25        else:
26            res.append(f"{l}->{r-1}")
27        
28        return res