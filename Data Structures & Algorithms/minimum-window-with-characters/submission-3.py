class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        window = {}
        t_freq_map = dict()
        for char in t:
            t_freq_map[char] = t_freq_map.get(char, 0)+1
        have = 0
        need = len(t_freq_map)
        res, resLen = [-1, -1], float("infinity")
        l = 0
        for r in range(len(s)):
            char = s[r]
            window[char] = window.get(char, 0) + 1
            if char in t_freq_map and window[char] == t_freq_map[char]:
                have+=1
            while have == need:
                if r-l+1 < resLen:
                    res = [l,r]
                    resLen = r-l+1
                window[s[l]] -=1
                if s[l] in t_freq_map and window[s[l]] < t_freq_map[s[l]]:
                    have -=1
                l+=1
        l, r = res
        if resLen != float("infinity"):
            return s[l:r+1]
        return ""
        
                


        