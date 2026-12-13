class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count=0
        def traverse(rows,cols):

            if (min(rows,cols)<0 or  rows==len(grid) or cols==len(grid[0]) or  grid[rows][cols] =="0" or (rows,cols) in visited):
                return 
            visited.add((rows,cols))
            #print(visited)
            traverse(rows+1,cols)
            traverse(rows-1,cols)
            traverse(rows,cols-1)
            traverse(rows,cols+1)
            

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if (row,col) not in visited and grid[row][col] not in [-1,"0"]:
                    print(row,col)
                    traverse(row,col)
                    count+=1
        print(grid)
        return count

        