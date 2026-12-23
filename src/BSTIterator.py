# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"Treenode({self.val})"


class BSTIterator:
    def _append_left(self, root: TreeNode | None):
        """In-order traversal"""
        while root:
            self.stack.append(root)
            root = root.left

    def __init__(self, root: TreeNode | None):
        self.stack: list[TreeNode] = []
        """Node stack"""
        if not root:
            return
        self._append_left(root)

    def next(self) -> int:
        node = self.stack.pop()
        self._append_left(node.right)
        return node.val

    def hasNext(self) -> bool:
        return bool(len(self.stack))


if __name__ == "__main__":
    # [7, 3, 15, None, None, 9, 20]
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
