
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        # 1. Count required character frequencies
        countT = {}

        for char in t:
            countT[char] = countT.get(char, 0) + 1

        # 2. Initialize sliding window
        window = {}

        have = 0
        need = len(countT)

        left = 0

        minLen = float("inf")
        result = (-1, -1)

        # 3. Expand the window
        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            # 4. Check if a required character is satisfied
            if char in countT and window[char] == countT[char]:
                have += 1

            # 5. Shrink while the window is valid
            while have == need:

                # Update minimum window
                currentLen = right - left + 1

                if currentLen < minLen:
                    minLen = currentLen
                    result = (left, right)

                # Remove leftmost character
                leftChar = s[left]
                window[leftChar] -= 1

                # Check if removing it invalidates the window
                if leftChar in countT and window[leftChar] < countT[leftChar]:
                    have -= 1

                left += 1

        # 6. Return the smallest valid substring
        if minLen == float("inf"):
            return ""

        left, right = result
        return s[left:right + 1]

