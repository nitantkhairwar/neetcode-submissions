class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hashmap1 = Counter(s1)
        hashmap2 = Counter()
        maxlen = len(s1)
        start = 0
        for end in range(len(s2)):
            hashmap2[s2[end]]+=1
            if (end - start+1) > maxlen:
                hashmap2[s2[start]]-=1
                if hashmap2[s2[start]] == 0:
                    del hashmap2[s2[start]]
                start+=1
            if (end - start + 1) == maxlen:
                if hashmap1 == hashmap2:
                    return True
                
        return False