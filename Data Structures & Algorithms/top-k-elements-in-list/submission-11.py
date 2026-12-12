class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1  = defaultdict(int)
        for num in nums:
            dict1[num]+=1
        result = sorted(dict1.items(), key = lambda x:x[1], reverse = True)
        return [item[0] for item in result[:k]]