class Solution:
    def trap(self, height: list[int]) -> int:
        leftmax=height[0]
        n=len(height)-1
        rightmax=height[n]
        l,r=0,n
        ans=0
        while(l<r):
            if leftmax<=rightmax:
                l+=1
                leftmax=max(leftmax,height[l])
                ans+=leftmax-height[l]
            else:
                r-=1
                rightmax=max(rightmax,height[r])
                ans+=rightmax-height[r]
        return ans

        