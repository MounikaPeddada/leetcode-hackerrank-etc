class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        lp=1
        rp=1
        ans=[1]*n
        for i in range(n):
            ans[i]=lp
            lp*=nums[i]
        for j in range(n-1,-1,-1):
            ans[j]*=rp
            rp*=nums[j]
        return ans
            
            
            
            
            


            
        