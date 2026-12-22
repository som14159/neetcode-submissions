class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        for i in nums:
            if i in m:
                m[i] += 1
                continue
            m[i] = 1
        sorted_m = sorted(m.items(), key=lambda item: item[1],reverse=True)
        result = []
        for i in range(k):
            result.append(sorted_m[i][0])
        return result
            