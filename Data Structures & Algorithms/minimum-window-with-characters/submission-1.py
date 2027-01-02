
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        # 1. Build the required frequency dictionary
        main_dict = {}

        for char in t:
            main_dict[char] = main_dict.get(char, 0) + 1

        # 2. Initialize variables
        sub_dict = {}

        need = len(main_dict)
        have = 0

        left = 0

        min_len = float("inf")
        result = ""

        # 3. Expand the window
        for right in range(len(s)):

            char = s[right]
            sub_dict[char] = sub_dict.get(char, 0) + 1

            # 4. Check whether this character
            # satisfies its required frequency
            if char in main_dict and sub_dict[char] == main_dict[char]:
                have += 1

            # 5. Shrink while all requirements are satisfied
            while have == need:

                # Update minimum window
                window_len = right - left + 1

                if window_len < min_len:
                    min_len = window_len
                    result = s[left:right + 1]

                # Character leaving the window
                left_char = s[left]

                sub_dict[left_char] -= 1

                # Check whether removing it breaks a requirement
                if left_char in main_dict and sub_dict[left_char] < main_dict[left_char]:
                    have -= 1

                left += 1

        return result

