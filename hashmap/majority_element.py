class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        a = len(nums)
        b = {}
        for i in range(0, a):                    # fix 1: a, not a-1
            b[nums[i]] = b.get(nums[i], 0) + 1   # fix 2: .get with default 0
        return max(b, key=b.get)                 # fix 3: max by value, not key