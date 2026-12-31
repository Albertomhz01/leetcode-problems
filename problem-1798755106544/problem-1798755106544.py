# Last updated: 12/31/2026, 4:11:46 PM
1class Solution:
2    def searchInsert(self, nums: list[int], target: int) -> int:
3        if target > nums[-1]:
4            return len(nums)
5        elif target < nums[0]:
6            return 0
7
8        def binary_search(arr, target):
9            left = 0
10            right = len(arr) - 1
11
12            while left <= right:
13                mid = int((left + right) / 2)
14                print(mid)
15
16                if arr[mid] == target:
17                    return mid
18                
19                elif arr[mid] < target:
20                    left = mid + 1
21
22                else:
23                    right = mid - 1
24
25            if target > arr[mid]:
26                return mid + 1
27            else:
28                return mid
29        
30        return binary_search(nums, target)