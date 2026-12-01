class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """

        # result = []

        # for i in range (len(intervals)):

        #     start = intervals[i][0]

        #     end = intervals [i][1]

        #     start1 = newInterval[0]
        #     end1 = newInterval[1]
        #     if not result or result[-1][1] < start1:

        #         result.append([start,end])

        #     else:

        #         result[-1][1] = max(result[-1][1] , end1)

        # return result        

        result = []

        i = 0

        n = len(intervals)

        start , end = newInterval
        # add all intervals that end before new interval

        while i< n and intervals[i][1] < start:

            result.append(intervals[i])
            i+=1
        # merege intervals
        while i < n and intervals[i][0] <= end:

            start = min(start , intervals[i][0])

            end = max(end , intervals[i][1])

            i+=1

        result.append([start , end])

        # add remaining intervals


        while i < n :
            result.append(intervals[i])


            i+=1

        return result        








        