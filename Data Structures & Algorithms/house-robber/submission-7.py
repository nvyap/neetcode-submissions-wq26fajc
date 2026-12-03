class Solution:
    def rob(self, nums: List[int]) -> int:
        one, second = 0,0
        for n in nums:
            temp = max(one, second+n)
            second = one
            one = temp
        return one

        