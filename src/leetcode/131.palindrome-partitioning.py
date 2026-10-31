#
# @lc app=leetcode id=131 lang=python3
#
# [131] Palindrome Partitioning
#

# @lc code=start
from tracemalloc import start


class Solution:
    def is_palindrome(self, s: str) -> bool:
        return s == s[::-1] if s else False
    
    def partition(self, s: str) -> list[list[str]]:
        if not s:
            return [[]]
        ans = []
        start = 0
        for end in range(1, len(s)+1):
            if self.is_palindrome(s[start:end]):
                for partition in self.partition(s[end:]):
                    ans.append([s[start:end]] + partition)
        return ans

    def partition_dp(self, s: str) -> list[list[str]]:
        def dfs(i: int):
            if i == n:
                ans.append(t[:])
                return
            for j in range(i, n):
                if f[i][j]:
                    t.append(s[i : j + 1])
                    dfs(j + 1)
                    t.pop()

        n = len(s)
        f = [[False] * n for _ in range(n)]
        print(f)
        for i in range(n - 1, -1, -1):
            f[i][i] = True
            for j in range(i + 1, n):
                f[i][j] = s[i] == s[j] and (j == i + 1 or f[i + 1][j - 1])
        ans = []
        t = []
        dfs(0)
        return ans
        
# @lc code=end

if __name__ == "__main__":
    s = "cdd"
    s = "ababababababababababababcbabababababababababababa"
    solution = Solution()
    print(solution.partition_dp(s))