class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) > 0:
            longest = 1
        else:
            return 0
        l = 0
        r = 0
        curr = set()
        while r < len(s):
            char_r = s[r]
            while char_r in curr and l < r:
                    curr.remove(s[l])
                    l += 1
            curr.add(char_r)
            r += 1
            if (r - l + 1) > longest:
                longest = len(curr)
        return longest
            
        