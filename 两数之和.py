from linecache import cache
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #暴力解法
        for i, item in enumerate(nums):
            for j in range(i+1, len(nums) ):
                post = nums[j]
                if item + post == target:
                    return [i, j]
        return []

class Solution2:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #哈希表存储
        cache = {}
        for i, item in enumerate(nums):
            cache[item] = i
        for i, item in enumerate(nums):
            other = target - item
            if other in cache and cache[other] != i:
                return [i, cache[other]]


nums = [2,7,11,15]
target = 22
print(Solution().twoSum(nums, target))

nums = [3,2,4]
target = 6
print(Solution2().twoSum(nums, target))

