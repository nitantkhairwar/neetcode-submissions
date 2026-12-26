class Solution:
    def maxArea(self, h: List[int]) -> int:
        maxarea = float("-inf")
        n = len(h)-1
        left = 0
        right = n
        while left < right:
            currarea = min(h[left], h[right])*n
            if h[left]< h[right]:
                left+=1
            else:
                right-=1
            maxarea = max(currarea, maxarea)
            n-=1
        return maxarea

