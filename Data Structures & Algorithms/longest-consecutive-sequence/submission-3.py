class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        m = {}
        for i in nums:
            m[i] = 1
        result = 0
        for i in nums:
            longest_seq = 1
            j = i
            while m.get(j + 1, 0) != 0:
                m[j + 1] = 0
                longest_seq += 1
                j += 1
            j = i
            while m.get(j - 1, 0) != 0:
                m[j - 1] = 0
                longest_seq += 1
                j -= 1
            result = max(result, longest_seq)
        return result
