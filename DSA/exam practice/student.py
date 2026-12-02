class Node:
    def __init__(self, key, name):
        self.key = key
        self.name = name
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # 1. Insert
    def insert(self, root, key, name):
        if root is None:
            return Node(key, name)
        if key < root.key:
            root.left = self.insert(root.left, key, name)
        elif key > root.key:
            root.right = self.insert(root.right, key, name)
        return root

    # 2. Display sorted (Inorder)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(f"{root.key}:{root.name}", end="  ")
            self.inorder(root.right)

    # 3. Search
    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)

    # 4. Count Leaf Nodes (no left and no right child)
    def countLeaves(self, root):
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        return self.countLeaves(root.left) + self.countLeaves(root.right)

    # Helper to find smallest node (used in delete)
    def findMin(self, root):
        while root and root.left:
            root = root.left
        return root

    # 5. Delete
    def delete(self, root, key):
        if root is None:
            return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            # 2 children: copy smallest from right side
            temp = self.findMin(root.right)
            root.key = temp.key
            root.name = temp.name
            root.right = self.delete(root.right, temp.key)
        return root


# --- Main Execution ---
b = BST()
info = [
    (104, "Riya"),
    (102, "Aarav"),
    (107, "Sneha"),
    (101, "Karan"),
    (103, "Meera"),
    (106, "Vikram")
]

for roll, name in info:
    b.root = b.insert(b.root, roll, name)

print("Sorted Students:")
b.inorder(b.root)

res = b.search(b.root, 103)
print("\nSearch 103:", f"Found {res.name}" if res else "Not Found")

print("Total Leaf Nodes:", b.countLeaves(b.root))

b.root = b.delete(b.root, 102)
print("After Deleting 102:")
b.inorder(b.root)