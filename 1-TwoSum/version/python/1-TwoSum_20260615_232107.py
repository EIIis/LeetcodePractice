# Last updated: 6/15/2026, 11:21:07 PM
1class Solution(object):
2    def twoSum(self, nums, target):
3        """
4        :type nums: List[int]
5        :type target: int
6        :rtype: List[int]
7        """
8        hm = {}
9
10        for i, n in enumerate(nums):
11            result = target - n
12            if result in hm:
13                return [hm[result], i]
14            else:
15                hm[n] = i
16        return []
17