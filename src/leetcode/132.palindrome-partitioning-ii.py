#
# @lc app=leetcode id=132 lang=python3
#
# [132] Palindrome Partitioning II
#

# @lc code=start
class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        f = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            f[i][i] = True
            for j in range(i + 1, n):
                f[i][j] = s[i] == s[j] and (j == i + 1 or f[i + 1][j - 1])
        g = list(range(n))
        for i in range(1, n):
            for j in range(i+1):
                if f[j][i]:
                    g[i] = min(g[i], g[j-1]+1) if j else 0
        return g[-1]
        
# @lc code=end

if __name__ == "__main__":
    s = "aab"
    print(Solution().minCut(s))