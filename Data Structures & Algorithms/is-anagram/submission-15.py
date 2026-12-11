class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_unique, t_unique = set(s), set(t)
        s_counter, t_counter = {}, {}

        for a,b in zip(s_unique,t_unique):
            s_counter[a] = 0
            t_counter[b] = 0

        for letter in s:
            for key,value in s_counter.items():
                if letter == key:
                    s_counter[key] +=1
        
        for letter in t:
            for key,value in t_counter.items():
                if letter == key:
                    t_counter[key] +=1
        


        for letter in s_unique:
            if letter not in t_unique:
                return False
            s_letter_count = s_counter[letter]
            t_letter_count = t_counter[letter]
            
            if s_letter_count != t_letter_count:
                return False
        
        return True
        