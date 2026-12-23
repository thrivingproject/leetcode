# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"Treenode({self.val})"


class BSTIterator:
    def _visit(self, root: TreeNode | None):
        """In-order traversal"""
        if not root:
            return
        self._visit(root.left)
        self.nodes.append(root.val)
        self._visit(root.right)

    def __init__(self, root: TreeNode | None):
        self.nodes = []
        self._visit(root)
        self.i = 0

    def next(self) -> int:
        node = self.nodes[self.i]
        self.i += 1
        return node

    def hasNext(self) -> bool:
        return self.i < len(self.nodes)


if __name__ == "__main__":
    root = TreeNode(7)
    root.left = TreeNode(3)
    root.right = TreeNode(15)
    root.right.left = TreeNode(9)
    root.right.right = TreeNode(20)
    b = BSTIterator(root)
    print(b.next())
    print(b.next())
    print(b.next())
    print(b.next())
    print(b.hasNext())
    print(b.next())
    print(b.hasNext())
