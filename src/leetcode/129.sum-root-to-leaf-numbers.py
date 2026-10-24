#
# @lc app=leetcode id=129 lang=python3
#
# [129] Sum Root to Leaf Numbers
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self, node: TreeNode | None, current_num: int, current_sum: int) -> int:
        current_num = current_num * 10 + node.val
        if not node.left and not node.right:
            return current_num + current_sum
        current_sum = self.dfs(node.left, current_num, current_sum) if node.left else current_sum
        current_sum = self.dfs(node.right, current_num, current_sum) if node.right else current_sum
        return current_sum
    def sumNumbers(self, root: TreeNode | None) -> int:
        return self.dfs(root, 0, 0)
# @lc code=end
if __name__ == "__main__":
    from collections import deque
    solution = Solution()
    ipt = [1, 2, 3]
    root = TreeNode(ipt[0])
    queue = deque([root])
    i = 1
    while queue and i < len(ipt):
        node = queue.popleft()
        if ipt[i] is not None:
            node.left = TreeNode(ipt[i])
            queue.append(node.left)
        i += 1
        if i < len(ipt) and ipt[i] is not None:
            node.right = TreeNode(ipt[i])
            queue.append(node.right)
        i += 1
    print(solution.sumNumbers(root))

