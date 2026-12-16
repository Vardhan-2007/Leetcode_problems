class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0

        is_negative = x < 0
        if is_negative:
            x = -x

        s = ""
        while x != 0:
            d = x % 10
            s += str(d)
            x //= 10

        # Compare against 32-bit string limits before calling int()
        limit = "2147483648" if is_negative else "2147483647"
        if len(s) > len(limit) or (len(s) == len(limit) and s > limit):
            return 0

        return -int(s) if is_negative else int(s)