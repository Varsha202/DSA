class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)

        if n == 1:
            return 0
        avg_min = 2 ** 31 - 1
        total = sum(nums)
        s = 0
        lst = []

        for i in range(0,n-1):

            s += nums[i]
            avg1 = s // (i+1)
            avg2 = (total - s) // (n - i - 1)

            avg = abs(avg1 - avg2)
            lst.append(avg)
        
        lst.append(abs(total//n))
        return lst.index(min(lst))