class Solution(object):
    def reversePairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # It will give TLE 
        # count = 0
        # for i in range(len(nums)):

        #     for j in range(i+1 , len(nums)):


        #         if nums[i] > 2 * nums[j]:

        #             count +=1

        # return count        

        # Optimal approach


        def mergesort(nums , low , high):

            if low>=high:

                return 0

            mid = (low+high)//2 

            count = 0

            count += mergesort(nums , low , mid)

            count += mergesort(nums , mid+1 , high)


            #count cross pairs logics


            right = mid + 1

            for i in range(low , mid+1):
                while right <= high and nums[i] > 2*nums[right]:

                    right +=1

                count = count + (right - (mid+1))


                # now finalll merge


            temp = []

            left = low
            right = mid+1

            while left <=  mid and right <= high:
                if nums[left]  <= nums[right]:

                    temp.append(nums[left])
                    left+=1

                else:

                    temp.append(nums[right])

                    right +=1

            while left <= mid:
                temp.append(nums[left])

                left+=1

            while right <=high:

                temp.append(nums[right])

                right +=1


            for i in range(len(temp)):

                nums[low+i] = temp[i]

            return count

        return mergesort(nums,0,len(nums)-1)        



        
        