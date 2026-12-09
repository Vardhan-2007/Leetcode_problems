from collections import Counter
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        freq=Counter(digits)
        count=0

        for d1 in range(1,10):
            if freq[d1]==0:
                continue
            for d2 in range(0,10):
                if freq[d2]==0:
                    continue
                for d3 in range(0,10,2):
                    needed=Counter([d1,d2,d3])
                    if all(freq[d]>=needed[d] for d in needed):
                        count+=1
        return count
