class Solution(object):
    def minimumPushes(self, word):
        """
        :type word: str
        :rtype: int
        """
        from collections import Counter
        a = Counter(word)
        sort = sorted(a.values() , reverse = True)
        
        mi = 0
        
        for i , count in enumerate(sort):
            push = i//8 + 1
            mi += push * count
        
        return mi 

