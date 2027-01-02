# LeetCode 36: Valid Sudoku (Medium)
# Approach: one bitmask per row, column and box records the digits seen.
# Time: O(1), Space: O(1), since the board is always 9x9


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9

        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == ".":
                    continue

                bit = 1 << int(value)
                box_idx = (r // 3) * 3 + (c // 3)

                if (rows[r] & bit) or (cols[c] & bit) or (boxes[box_idx] & bit):
                    return False

                rows[r] |= bit
                cols[c] |= bit
                boxes[box_idx] |= bit

        return True


if __name__ == "__main__":
    print("Enter 9 rows of 9 characters, using . for empty cells:")
    board = [list(input().strip()) for _ in range(9)]
    print(Solution().isValidSudoku(board))
