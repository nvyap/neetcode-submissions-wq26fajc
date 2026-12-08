class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac = set()
        atl = set()
        res = []
        def dfs(r,c,visit, prevh):
            if r<0 or c<0 or r==rows or c==cols or (r,c) in visit or heights[r][c] < prevh:
                return False
            else:
                visit.add((r,c))
                dfs(r+1,c,visit,heights[r][c])
                dfs(r-1,c,visit,heights[r][c])
                dfs(r,c+1,visit,heights[r][c])
                dfs(r,c-1,visit,heights[r][c])
            return True
        
        for r in range(rows):
            for c in range(cols):
                dfs(0,c,pac,-1)
                dfs(r,0,pac,-1)

        for r in range(rows):
            for c in range(cols):
                dfs(rows-1,c,atl,-1)
                dfs(r,cols-1,atl,-1)
        
        for r in range(rows):
            for c in range(cols):
                if (r,c) in atl and (r,c) in pac:
                    res.append([r,c])
        return res
        
        