class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        seen = set()
        if source == destination:
            return True
        delta = defaultdict(list)
        for i , j in edges:
            delta[i].append(j)
            delta[j].append(i)

        seen.add(source)

        def dfs(i):
            if i == destination:
                return True
            for i in delta[i]:
                if i not in seen:
                    seen.add(i)
                    if dfs(i):
                        return True
            return False


        return dfs(source)
