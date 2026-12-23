from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"Treenode({self.val})"


def build_tree(values: list[int | None]):
    if not values or values[0] is None:
        raise ValueError("Bad values list")

    root = TreeNode(values[0])
    # Each queue entry pairs a node with the expression that reaches it
    queue = deque([(root, "root")])
    i = 1

    print(f"root = TreeNode({values[0]})")

    while queue and i < len(values):
        current, path = queue.popleft()

        # Assign left child
        if values[i] is not None:
            current.left = TreeNode(values[i])
            print(f"{path}.left = TreeNode({values[i]})")
            queue.append((current.left, f"{path}.left"))
        i += 1

        # Assign right child
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            print(f"{path}.right = TreeNode({values[i]})")
            queue.append((current.right, f"{path}.right"))
        i += 1

    return root


if __name__ == "__main__":
    test = [7, 3, 15, None, None, 9, 20]
    build_tree(test)
