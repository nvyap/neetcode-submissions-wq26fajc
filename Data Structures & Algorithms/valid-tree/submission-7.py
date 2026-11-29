class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = {i:[] for i in range(n)}
        visit = set()
        for s,d in edges:
            adj_list[s].append(d)
            adj_list[d].append(s)
        
        def dfs(node,parent):
            if node in visit:
                return False
            #if adj_list[node] == []:
            #    return True
            visit.add(node)
            for n in adj_list[node]:
                if n == parent: continue
                if not dfs(n,node): return False
            return True
        
        return dfs(0,-1) and len(visit) == n
            
        
        