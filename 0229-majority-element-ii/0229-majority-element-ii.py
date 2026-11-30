class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums) 
        freq = {}

        result = []

        for i in range(len(nums)):

            freq[nums[i]] = freq.get(nums[i],0)+1

        for num in freq :

            if freq[num] > n//3 :

                result.append(num)

        return result        