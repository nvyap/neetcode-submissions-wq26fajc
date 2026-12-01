class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        req = {i:[] for i in range(n)}
        visit = set()
        for s,d in edges:
            req[s].append(d)
            req[d].append(s)
        def dfs(node, parent):
            if node in visit:
                return False
            visit.add(node)
            for n in req[node]:
                if n == parent:
                    continue
                if not dfs(n,node): return False
            return True
        return dfs(0,-1) and len(visit) == n

        