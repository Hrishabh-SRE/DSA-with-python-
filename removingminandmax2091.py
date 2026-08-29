class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        mini, mine=-1, 1e5
        maxi, maxe=-1, -1e5
        delno=0
        if(len(nums)==1): 
            delno=1
            return delno
        for i in range(0, len(nums)):
            if nums[i]<mine:
                mine=nums[i]
                mini=i
            if nums[i]>maxe:
                maxe=nums[i]
                maxi=i
        
        n=len(nums)

      You have three possibilities:

# Remove both from the left
# Remove both from the right
# Remove min from left and max from right (or vice versa)
        if mini>maxi:
            mini,maxi=maxi,mini

        left=maxi+1
        right=n-mini
        side= (mini+1)+(n-maxi)

        return min(left,right,side)
