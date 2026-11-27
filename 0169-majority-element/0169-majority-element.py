class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        # """
        # freq = {}
        # n = len(nums)
        # for i in range(len(nums)):
        #     freq[nums[i]] = freq.get(nums[i],0) + 1

        #     if freq[nums[i]] > n//2:
        #         return nums[i]


                # ALSO use boye - moore algo for space optimization

        count = 0
        candidate = None

        for num in nums:
            if count == 0:

                candidate = num
            if num == candidate:

                count +=1

            else:
                count -= 1

        return candidate                     

        