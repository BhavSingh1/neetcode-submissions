
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        count = [0] * 128

        for char in t:
            count[ord(char)] += 1

        missing = len(t)
        left = 0

        min_len = float("inf")
        start = 0

        for right, char in enumerate(s):

            idx = ord(char)

            if count[idx] > 0:
                missing -= 1

            count[idx] -= 1

            while missing == 0:

                window_len = right - left + 1

                if window_len < min_len:
                    min_len = window_len
                    start = left

                left_idx = ord(s[left])
                count[left_idx] += 1

                if count[left_idx] > 0:
                    missing += 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]
