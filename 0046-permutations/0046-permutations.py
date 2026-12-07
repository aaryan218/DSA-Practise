class Solution(object):
    def permute(self, nums):
        from itertools import permutations

        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        a = list(itertools.permutations(nums))
        return a
        