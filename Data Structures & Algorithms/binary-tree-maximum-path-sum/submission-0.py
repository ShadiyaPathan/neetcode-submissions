# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            left_max = max(0, dfs(node.left))
            right_max = max(0, dfs(node.right))

            # Update max path sum if the path splits at this node
            res[0] = max(res[0], node.val + left_max + right_max)

            # Return max gain achievable when extending to the parent
            return node.val + max(left_max, right_max)

        dfs(root)
        return res[0]