class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left_pointer = 0
        right_pointer = len(heights) - 1
        biggest_area = min(heights[left_pointer], heights[right_pointer]) * (right_pointer - left_pointer)


        while left_pointer < right_pointer:
            lh: int = heights[left_pointer]
            rh: int = heights[right_pointer]

            # print(f"lh: {left_height}")
            # print(f"rh: {right_height}")

            area: int = min(lh,rh) * (right_pointer - left_pointer)
            if area > biggest_area:
                biggest_area = area
            
            if heights[left_pointer] <= heights[right_pointer]:
                left_pointer += 1
            else:
                right_pointer -=1

        return biggest_area
if __name__ == "__main__":
    heights=[1,7,2,5,4,7,3,6]
    a = Solution().maxArea(heights)
    print(a)
    