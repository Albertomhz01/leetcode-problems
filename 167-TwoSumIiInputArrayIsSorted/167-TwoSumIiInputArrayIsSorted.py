# Last updated: 12/9/2026, 10:52:03 AM
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map = {}

        for ii, n in enumerate(numbers):
            diff = target - n
            if diff in map:
                return [map[diff]+1, ii+1]
            map[n] = ii
        return
        