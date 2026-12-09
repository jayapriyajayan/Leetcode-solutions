class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1] * (rowIndex + 1)

        for i in range(2, rowIndex + 1):
            # update from right to left so we don't overwrite values we still need
            for j in range(i - 1, 0, -1):
                row[j] = row[j] + row[j - 1]

        return row