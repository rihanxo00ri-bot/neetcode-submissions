class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.order = 0

        def inorder(node: Optional[TreeNode]) -> int:
            if not node:
                return -1

            if node.left:
                left = inorder(node.left)
                if left != -1:
                    return left

            self.order += 1
            if self.order == k:
                return node.val

            if node.right:
                right = inorder(node.right)
                if right != -1:
                    return right

            return -1

        return inorder(root)