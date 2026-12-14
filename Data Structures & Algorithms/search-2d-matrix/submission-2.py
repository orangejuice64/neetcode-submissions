class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binary_search(array: list[int], target: int):
            left = 0
            right = len(array)-1

            while left <= right:
                mid = (left+right)//2
                guess = array[mid]
                if array[mid] == target:
                    return mid
                elif guess < target:
                    left = mid + 1
                else:
                    right = mid -1
            return None
        
        for row in matrix:
            if target in range(row[0], row[-1]+1):
                result = binary_search(row, target)
                
                if result != None:
                    return True
        return False
        