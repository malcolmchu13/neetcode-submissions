# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.pre = 0   # next node to create
        self.ino = 0   # next node whose left side is finished

        def dfs(stop):
            if self.ino == len(inorder) or inorder[self.ino] == stop:
                return None               

            root = TreeNode(preorder[self.pre])
            self.pre += 1

            root.left = dfs(root.val)      
            self.ino += 1                 
            root.right = dfs(stop)         
            
            return root

        return dfs(None)

        
