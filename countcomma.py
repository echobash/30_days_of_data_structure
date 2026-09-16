class Solution:
    def countCommas(self, n: int) -> int:
        100
        1000
        10000
        100000
        if n < 1000:
            return 0
        elif 1000 <= n and n < 10000:
            return 1
        elif n >= 10000:
            return 1
