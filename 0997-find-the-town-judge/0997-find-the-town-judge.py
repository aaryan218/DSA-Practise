class Solution(object):
    def findJudge(self, n, trust):
        delta = defaultdict(int)
        for i , j in trust:
            delta[i] -= 1
            delta[j] += 1
        for i in range(1,n+1):
            if delta[i] == n-1:
                return i
        return -1