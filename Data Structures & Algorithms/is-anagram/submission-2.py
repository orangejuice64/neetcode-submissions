class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        s_unique_characters = set(s)

        s_letter_counter_dict = {}

        for character in s_unique_characters:
            s_letter_counter_dict[character] = 0
        
        for letter in s:
            for key,value in s_letter_counter_dict.items():
                if letter == key:
                    s_letter_counter_dict[key]+=1
        
        t_unique_characters = set(t)
        t_letter_counter_dict = {}

        for character in t_unique_characters:
            t_letter_counter_dict[character] = 0
        for letter in t:
            for key,value in t_letter_counter_dict.items():
                if letter == key:
                    t_letter_counter_dict[key]+=1

        for letter in s_unique_characters:
            if letter not in t_unique_characters:
                return False
            s_letter_count = s_letter_counter_dict[letter]
            t_letter_count = t_letter_counter_dict[letter]
            
            if s_letter_count != t_letter_count:
                return False
        
        return True
        