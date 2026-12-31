class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maximum = 0
        hashmap = defaultdict(int)
        start = 0
        for end in range(len(s)):
            hashmap[s[end]]+=1
            while hashmap[s[end]] > 1:
                hashmap[s[start]]-=1
                start+=1
                continue
            maximum = max(maximum, end-start+1)
        return maximum
