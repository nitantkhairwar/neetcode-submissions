class Solution:
    def trap(self, h: List[int]) -> int:
        n = len(h)
        leftmax = [0]*n
        leftmax[0] = h[0]
        for i in range(1,n):
            leftmax[i] = max(leftmax[i-1], h[i])
        rightmax =[0]*n
        rightmax[n-1] = h[n-1]
        for i in range(n-2, -1,-1):
            rightmax[i] = max(rightmax[i+1], h[i])
        max_water= 0
        for i in range(n):
            if h[i] <= min(rightmax[i], leftmax[i]):
                max_water += min(leftmax[i], rightmax[i]) - h[i]
        return max_water
