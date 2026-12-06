class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:

        if len(p) > len(s):
            return []

        p_count = [0] * 26
        window = [0] * 26

        for i in p:
            p_count[ord(i) - ord('a')] += 1

        result = []
        k = len(p)

        for i in range(len(s)):

            window[ord(s[i]) - ord('a')] += 1

            if i >= k:
                window[ord(s[i-k]) - ord('a')] -= 1

            if window == p_count:
                result.append(i-k+1)

        return result