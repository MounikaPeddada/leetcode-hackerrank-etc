class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans=[]
        n=len(nums)
        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            if nums[i]>0:
                break
            l=i+1
            r=n-1
            target=0-nums[i]
            while(l<r):
                cs=nums[l]+nums[r]
                if(cs==target):
                   ans.append([nums[i],nums[l],nums[r]])
                   l+=1
                   r-=1
                   while(l<r) and nums[l]==nums[l-1]:
                    l+=1
                   while(l<r) and nums[r]==nums[r+1]:
                    r-=1
                
                elif(cs>target):
                   r-=1
                else:
                   l+=1
        return ans
        
        