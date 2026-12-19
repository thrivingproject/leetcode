# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


class Solution:
    def __init__(self) -> None:
        self.nodes: deque[TreeNode] = deque()  # Push onto, then popleft

    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        self.preorder_traverse(root)
        while self.nodes:
            head = self.nodes.popleft()
            if not self.nodes:
                head.left = None
                head.right = None
                return
            head.left = None
            head.right = self.nodes[0]

    def preorder_traverse(self, root: TreeNode | None):
        # Visit node, trav left, trav right
        if not root:
            return
        self.nodes.append(root)
        self.preorder_traverse(root.left)
        self.preorder_traverse(root.right)


if __name__ == "__main__":
    # [1,2,5,3,4,null,6]
    head = TreeNode(1)
    l = head.left = TreeNode(2)
    r = head.right = TreeNode(5)
    l.left = TreeNode(3)
    l.right = TreeNode(4)
    r.left = None
    r.right = TreeNode(6)
    Solution().flatten(head)
