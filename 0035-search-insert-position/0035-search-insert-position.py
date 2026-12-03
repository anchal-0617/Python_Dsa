class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n = len(nums)
        left = 0
        right = n
        
        while left < right:
            mid = (left + right)//2

            if target <= nums[mid]:
                right = mid
            
            else:
                left = mid +1
        return left        
              

        


            

        