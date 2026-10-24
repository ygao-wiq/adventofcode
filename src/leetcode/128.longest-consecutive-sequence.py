#
# @lc app=leetcode id=128 lang=python3
#
# [128] Longest Consecutive Sequence
#

# @lc code=start
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        from collections import defaultdict
        ans = 0
        s = set(nums)
        # d = defaultdict(int)
        # for n in nums:
        #     y = n
        #     while y in s:
        #         s.remove(y)
        #         y += 1
        #     d[n] = d[y] + y - n
        #     ans = max(ans, d[n])
        # return ans
        for n in nums:
            if n - 1 not in s:
                y = n + 1
                while y in s:
                    s.remove(y)
                    y += 1
                ans = max(ans, y - n)
        return ans
        
# @lc code=end

