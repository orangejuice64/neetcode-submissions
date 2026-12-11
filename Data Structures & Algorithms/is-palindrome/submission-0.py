class Solution:
    def isPalindrome(self, s: str) -> bool:
        string_fixed = ""

        for char in s:
            if char.isalnum():
                string_fixed += char.lower()
        
        left_pointer = 0
        right_pointer = len(string_fixed) - 1

        while left_pointer < right_pointer:
            # print(f"string[left_pointer]: {string_fixed[left_pointer]}")
            # print(f"string[right_pointer]: {string_fixed[right_pointer]}")
            if string_fixed[left_pointer] != string_fixed[right_pointer]:
                return False
            else:
                left_pointer += 1
                right_pointer -= 1
        return True