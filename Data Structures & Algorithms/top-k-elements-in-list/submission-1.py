class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        for i in nums:
            m[i] = m.get(i,0) + 1
        sorted_m = sorted(m.items(), key=lambda item: item[1],reverse=True)
        result = []
        for i in range(k):
            result.append(sorted_m[i][0])
        return result
            