class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def height(node: Optional[TreeNode]) -> int:
            nonlocal ans
            if not node:
                return 0
            l = height(node.left)
            r = height(node.right)
            ans = max(ans, l + r)
            return max(l, r) + 1

        height(root)
        return ans