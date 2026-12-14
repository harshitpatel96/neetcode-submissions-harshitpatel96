# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: return True
        
        def getAllSubRoots(node, subRootVal):
            stack = [node]
            subRootNodes = []
            while stack:
                node = stack.pop()
                if node:
                    if node.val == subRootVal:
                        subRootNodes.append(node)
                    stack.append(node.left)
                    stack.append(node.right)
            
            return subRootNodes
        
        def exploreSubRootNodes(subRoot, subNode):
            if not subRoot and not subNode: return True
            if (not subNode and subRoot) or (not subRoot and subNode) or (subRoot.val != subNode.val): return False
            left = exploreSubRootNodes(subRoot.left, subNode.left)
            right = exploreSubRootNodes(subRoot.right, subNode.right)

            return left and right


        subRootNodes = getAllSubRoots(root, subRoot.val)

        return any([exploreSubRootNodes(subRoot, subNode) for subNode in subRootNodes])

