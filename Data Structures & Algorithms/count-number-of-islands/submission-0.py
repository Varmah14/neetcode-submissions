class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        
        def dfs(grid,i ,j):
            grid[i][j] = "0"
            dirs = [(1,0),(0,1),(-1,0),(0,-1)]
            for nr,nc in dirs:
                if 0 <= i+nr < rows and 0<=j+nc<cols and grid[i+nr][j+nc] == "1":
                    dfs(grid,i+nr,j+nc)
        
        
        
        count =0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    dfs(grid,i,j)
                    count += 1
        return count 
