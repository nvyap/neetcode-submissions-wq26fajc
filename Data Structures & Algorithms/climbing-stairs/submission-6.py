class Solution:
    def climbStairs(self, n: int) -> int:
        one,second = 1,1
        for i in range(n):
            temp = one
            one = one + second
            second = temp
        return second
        