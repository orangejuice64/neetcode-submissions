class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        result = nums[:]
        for number in nums[:]:
            result.append(number)
        return result