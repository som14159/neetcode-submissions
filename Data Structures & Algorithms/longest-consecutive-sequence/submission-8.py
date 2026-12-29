class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        distinct_nums = set(nums)
        longest_streak = 0
        for i in distinct_nums:
            if i - 1 in distinct_nums:
                continue
            streak = 1
            while i + 1 in distinct_nums:
                streak += 1
                i += 1
            longest_streak = max(longest_streak, streak)

        return longest_streak
