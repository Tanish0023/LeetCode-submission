class Solution:
    def checkBoundry(self, grid: list[list[int]], i, j, row, col) -> int:
        counter = 0
       
        # Check right
        if j == col - 1 or grid[i][j+1] == 0:
            counter += 1
        # Check left
        if j == 0 or grid[i][j-1] == 0:
            counter += 1

        # Check bottom
        if i == row - 1 or grid[i+1][j] == 0:
            counter += 1

        # Check top
        if i == 0 or grid[i-1][j] == 0:
            counter += 1

        return counter

    def islandPerimeter(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        total = 0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    total += self.checkBoundry(grid, i, j, row, col)

        return total