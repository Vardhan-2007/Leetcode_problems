class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0

        is_neg = x < 0
        # Reverse digits via string slicing and drop leading zeros
        rev_str = (str(-x) if is_neg else str(x))[::-1].lstrip("0")
        if not rev_str:
            return 0

        limit = "2147483648" if is_neg else "2147483647"
        if len(rev_str) > len(limit) or (len(rev_str) == len(limit) and rev_str > limit):
            return 0

        val = int(rev_str)
        return -val if is_neg else val