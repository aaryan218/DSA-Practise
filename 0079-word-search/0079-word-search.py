class Solution(object):
    def exist(self, board, word):

        row, col = len(board), len(board[0])
        path = set()
        board_count = Counter(ch for row in board for ch in row)
        word_count = Counter(word)

        if word_count - board_count:
            return False

        def dfs(r, c, i):

            if i == len(word):
                return True

            if (r < 0 or c < 0 or r >= row or c >= col or
                board[r][c] != word[i] or (r, c) in path):
                return False

            path.add((r, c))

            res = (dfs(r+1, c, i+1) or
                   dfs(r-1, c, i+1) or
                   dfs(r, c+1, i+1) or
                   dfs(r, c-1, i+1))

            path.remove((r, c))

            return res

        for i in range(row):
            for j in range(col):
                if dfs(i, j, 0):
                    return True

        return False