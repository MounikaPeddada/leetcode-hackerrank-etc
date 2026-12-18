class Solution:
    def maxArea(self, height: list[int]) -> int:
        #use 2 pointers 
        n=len(height)
        l=0
        r=n-1
        area=float(-inf)
        while(l<r):
            currlen=min(height[l],height[r])
            area=max(area,currlen*(r-l))
            if (height[l]<height[r]):
                l+=1
            else:
                r-=1
        return area




        