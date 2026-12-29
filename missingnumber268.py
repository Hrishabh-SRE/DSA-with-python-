class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        n= len(nums)
        for i in range(0, n):
            if i !=nums[i]:
                return i
        return n

#should be done using cyclic sort actually because of the range [0,n]

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        i=0

        while i<n:
            correct_ind=nums[i]
            if 0<=correct_ind<n  and nums[i]!=nums[correct_ind]:
                nums[i],nums[correct_ind]=nums[correct_ind],nums[i]
            else :
                i+=1
        
        for i in range(0, n):
            if i !=nums[i]:
                return i
        return n
