#
# @lc app=leetcode id=130 lang=python3
#
# [130] Surrounded Regions
#

# @lc code=start
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        def dfs(board, i, j):
            if not (0 <= i < len(board) and 0 <= j < len(board[0]) and board[i][j] == 'O'):
                return
            board[i][j] = 'T'
            for x, y in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                dfs(board, x, y)
        for i in range(len(board)):
            dfs(board, i, 0)
            dfs(board, i, len(board[0])-1)
        for j in range(len(board[0])):
            dfs(board, 0, j)
            dfs(board, len(board)-1, j)
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'T':
                    board[i][j] = 'O'

        
# @lc code=end

