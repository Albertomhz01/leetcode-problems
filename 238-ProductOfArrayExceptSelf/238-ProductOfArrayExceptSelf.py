# Last updated: 12/9/2026, 10:51:58 AM
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)
        ans = [1] * n
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        for i in range(n):
            ans[i] = prefix[i] * suffix[i]

        return ans