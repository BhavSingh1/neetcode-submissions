class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        k = len(s1)

        s1_count = {}
        window_count = {}

        # Build frequency map for s1
        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        # Build initial window frequency map
        for char in s2[:k]:
            window_count[char] = window_count.get(char, 0) + 1

        # Check initial window
        if s1_count == window_count:
            return True

        # Slide the window
        for right in range(k, len(s2)):

            # Add incoming character
            incoming = s2[right]
            window_count[incoming] = window_count.get(incoming, 0) + 1

            # Remove outgoing character
            outgoing = s2[right - k]
            window_count[outgoing] -= 1

            if window_count[outgoing] == 0:
                del window_count[outgoing]

            # Compare frequencies
            if s1_count == window_count:
                return True

        return False
