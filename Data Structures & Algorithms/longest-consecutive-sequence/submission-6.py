class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        m = {num: 1 for num in nums}
        result = 0
        for i in nums:
            if i - 1 in m:
                continue
            longest_seq = 1
            j = i
            while m.get(j + 1, 0) != 0:
                m[j + 1] = 0
                longest_seq += 1
                j += 1
            result = max(result, longest_seq)
        return result
