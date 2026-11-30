class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # product = 1
        # max_product = float('-inf')
        # for i in range(len(nums)):
        #     if nums[i] == 0 and product > 0:
        #         continue


        #     product *= nums[i]

            

        #     max_product = max(max_product , product)

        # return max_product    

        # Right Approach

        max_product = nums[0]

        min_product = nums[0]

        ans = nums[0]

        for i in range(1, len(nums)):

            current  = nums[i]
            new_max = max_product
            new_min = min_product

            max_product = max(current  , current  * new_max , current  * min_product)

            min_product = min(current  , current * new_max , current  * min_product)


            ans = max( ans , max_product)

        return ans    

    