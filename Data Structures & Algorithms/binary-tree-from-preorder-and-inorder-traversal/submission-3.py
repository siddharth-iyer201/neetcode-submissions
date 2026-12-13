# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder, inorder):
        roots = deque(preorder)
        inorder_index = {val: i for i, val in enumerate(inorder)}

        def build(left, right):
            if left > right:
                return None

            root = TreeNode(roots.popleft())
            mid = inorder_index[root.val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)