# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        res = []
        q.append(root)

        while q: 
            lengthq = len(q)
            fuck = []
            for i in range(lengthq): 
                curr = q.popleft()
                if curr: 
                    fuck.append(curr.val)
                    q.append(curr.left)
                    q.append(curr.right)
            if len(fuck) != 0:
                res.append(fuck)
        return res
        

