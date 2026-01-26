#31 leetcode 

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n= len(nums)
        breaking=-1
        for i in range(n-2, -1, -1):
            if nums[i]<nums[i+1]:
                 breaking =i 
                 print(breaking)
                 break

        if breaking==-1: nums.reverse()
        else:
            larger=-1
            for i in range(n-1, -1, -1):
                if nums[i]>nums[breaking]: 
                    larger=i
                    self.swap(nums,larger, breaking)
                    break
            
            nums[breaking+1:]= reversed(nums[breaking+1:])

    def swap(self, nums, largerind, breakind):
        temp = nums[largerind]
        nums[largerind]=nums[breakind]
        nums[breakind]=temp
        
#Approach
#The steps are the following:

#Find the break-point, i: Break-point means the first index i from the back of the given array where arr[i] becomes smaller than arr[i+1].
#For example, if the given array is {2,1,5,4,3,0,0}, the break-point will be index 1(0-based indexing). Here from the back of the array, index 1 is the first index where arr[1] i.e. 1 is smaller than arr[i+1] i.e. 5.
#To find the break-point, using a loop we will traverse the array backward and store the index i where arr[i] is less than the value at index (i+1) i.e. arr[i+1].
#If such a break-point does not exist i.e. if the array is sorted in decreasing order, the given permutation is the last one in the sorted order of all possible permutations. So, the next permutation must be the first i.e. the permutation in increasing order.
#So, in this case, we will reverse the whole array and will return it as our answer.
#If a break-point exists:
#Starting from the right of the array (index length - 1) going left (towards index 0) find the first element larger than the one at the breakpoint index. Call it larger index.
#Swap the number at the larger index with the number at the breakpoint index.
#Reverse everything on the right of the larger index (from larger + 1 to length -1).
