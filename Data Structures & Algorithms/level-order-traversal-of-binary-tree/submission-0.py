
from collections import deque
from typing import List, Optional
        
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res: List[List[int]] =[]
        queue = deque([root])  

        while queue:
            level_size = len(queue)
            level: List[int] = [] 
            for _ in range(level_size):
                node = queue.popleft()

                level.append(node.val)
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)  
            res.append(level)
        return res          

       
        