class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        n= len(nums)
        for i in range(0, n):
            if i !=nums[i]:
                return i
        return n

#should be done using cyclic sort actually because of the range [0,n]

