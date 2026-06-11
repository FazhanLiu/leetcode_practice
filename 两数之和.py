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


