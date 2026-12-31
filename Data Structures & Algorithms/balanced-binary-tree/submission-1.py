class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node: Optional[TreeNode]) -> tuple[bool, int]:
            if not node:
                return True, 0

            left_ok, left_h = dfs(node.left)
            if not left_ok:
                return False, 0

            right_ok, right_h = dfs(node.right)
            if not right_ok:
                return False, 0

            balanced = abs(left_h - right_h) <= 1
            return balanced, 1 + max(left_h, right_h)

        return dfs(root)[0]