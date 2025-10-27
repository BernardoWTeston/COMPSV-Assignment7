class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, employee_name, side):
        new_node = DoctorNode(employee_name)
        if self.root is None:
            if parent_name is None:
                self.root = new_node
                return True
            else:
                return False
        parent = self._find(self.root, parent_name)
        if not parent:
            return False
        if side.lower() == 'left':
            if parent.left is None:
                parent.left = new_node
                return True
            else:
                return False
        elif side.lower() == 'right':
            if parent.right is None:
                parent.right = new_node
                return True
            else:
                return False
        return False

    def _find(self, node, name):
        if node is None:
            return None
        if node.name == name:
            return node
        left = self._find(node.left, name)
        if left:
            return left
        return self._find(node.right, name)

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]


if __name__ == "__main__":
    tree = DoctorTree()
    tree.insert(None, "Dr. Smith", "left")
    tree.insert("Dr. Smith", "Dr. Adams", "left")
    tree.insert("Dr. Smith", "Dr. Baker", "right")
    tree.insert("Dr. Adams", "Dr. Clark", "left")
    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))
