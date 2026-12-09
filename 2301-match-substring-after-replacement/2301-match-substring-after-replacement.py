class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n=len(s)
        m=len(sub)
        mapping=defaultdict(set)
        for l in mappings:
            mapping[l[0]].add(l[1])
        for i in range(n-m+1):
            for j in range(m):
                if s[i+j]!=sub[j] and s[i+j] not in mapping[sub[j]]:
                    break
                if j==m-1:
                    return True
        return False