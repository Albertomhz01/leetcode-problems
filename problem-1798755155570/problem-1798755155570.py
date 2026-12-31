# Last updated: 12/31/2026, 4:12:35 PM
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
13                mid = (left + right) // 2
14
15                if arr[mid] == target:
16                    return mid
17                
18                elif arr[mid] < target:
19                    left = mid + 1
20
21                else:
22                    right = mid - 1
23
24            if target > arr[mid]:
25                return mid + 1
26            else:
27                return mid
28        
29        return binary_search(nums, target)