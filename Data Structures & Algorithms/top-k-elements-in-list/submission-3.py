class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n,0) + 1
        
        ordered = sorted(freq.items(), key=lambda v: v[1], reverse=True)
        top_k = [k[0] for k in ordered[:k]]
        return top_k