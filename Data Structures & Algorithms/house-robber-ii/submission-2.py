class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)<1:
            return 0
        def helper(lst):
            first, second = 0,0
            for n in lst:
                max_sum = max(second, first+n)
                first = second
                second = max_sum
            return second
        return max(helper(nums[1:]), helper(nums[:-1]))