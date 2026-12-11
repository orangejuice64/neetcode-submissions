class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_chars = {}

        for char in s:
            if char not in s_chars:
                s_chars[char] = s.count(char)

        t_chars = {}
        
        for char in t:
            if char not in t_chars:
                t_chars[char] = t.count(char)
        
        return s_chars == t_chars