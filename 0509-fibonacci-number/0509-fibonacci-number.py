class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        dp0 , dp1 = 0, 1
        for i in range(2 , n+1):
            dp0 , dp1 = dp1 , dp0 + dp1 
        return dp1