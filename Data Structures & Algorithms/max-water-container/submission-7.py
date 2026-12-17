class Solution:
    def maxArea(self, h: List[int]) -> int:
        max_area = float("-inf")
        left = 0
        right = len(h)-1
        n = len(h) - 1
        while left < right:
            curr_area = min(h[left], h[right])*n
            if h[left] < h[right]:
                left+=1
            else:
                right-=1
            max_area = max(max_area, curr_area)
            n-=1
        return max_area

            