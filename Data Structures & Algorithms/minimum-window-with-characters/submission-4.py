class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        count = {}

        for char in t:
            count[char] = count.get(char, 0) + 1

        missing = len(t)
        left = 0

        min_len = float("inf")
        result = (0, 0)

        for right, char in enumerate(s):

            if char in count:
                if count[char] > 0:
                    missing -= 1

                count[char] -= 1

            while missing == 0:

                window_len = right - left + 1

                if window_len < min_len:
                    min_len = window_len
                    result = (left, right)

                left_char = s[left]

                if left_char in count:
                    count[left_char] += 1

                    if count[left_char] > 0:
                        missing += 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[result[0]:result[1] + 1]

