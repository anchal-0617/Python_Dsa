class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # nums1 = set(nums)

        # longest = 0

        # for num in nums1:

        #     if num - 1 not in nums1:

        #         length = 1

        #         while num + length in nums1:
        #             length += 1

        #         longest = max(longest , length)    
        # return longest    
        
        # approch is correct , byt it fails some restriction
        # nums1 = set(nums)

        # longest = max(nums)
        # freq = {}
        # for num in nums:
        #     freq[num] = freq.get(num , 0)+1

        # count = 0   
        # max_count = 0 
        # for i in range(longest+1):
        #     if i in freq:

        #         count +=1

        #     else:
        #         count = 0

        #     max_count = max(max_count , count)

        # return max_count            

        # exact right approch

        nums1 = set(nums)

        count = 0
        max_count = 0

        for num in nums1:

            if num - 1 not in nums1:
                count = 1
                current = num

                while current+1 in nums1 :
            

                    current +=1
                    count +=1

                max_count = max(count , max_count)


        return max_count    



























        