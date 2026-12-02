# class Node:
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None


# class BST:
#     def __init__(self):
#         self.root = None

#     # 1. Insert a token number
#     def insert(self, root, key):
#         if root is None:
#             return Node(key)
#         if key < root.key:
#             root.left = self.insert(root.left, key)
#         elif key > root.key:
#             root.right = self.insert(root.right, key)
#         return root

#     # 2. Search for a token number
#     def search(self, root, key):
#         if root is None or root.key == key:
#             return root
#         if key < root.key:
#             return self.search(root.left, key)
#         return self.search(root.right, key)

#     # 3. Display all token numbers in sorted order (Inorder Traversal)
#     def inorder(self, root):
#         if root:
#             self.inorder(root.left)
#             print(root.key, end=" ")
#             self.inorder(root.right)

#     # 4a. Find smallest token number (leftmost node)
#     def find_min(self, root):
#         curr = root
#         while curr and curr.left:
#             curr = curr.left
#         return curr

#     # 4b. Find largest token number (rightmost node)
#     def find_max(self, root):
#         curr = root
#         while curr and curr.right:
#             curr = curr.right
#         return curr

#     # 5. Delete a token number
#     def delete(self, root, key):
#         if root is None:
#             return root

#         if key < root.key:
#             root.left = self.delete(root.left, key)
#         elif key > root.key:
#             root.right = self.delete(root.right, key)
#         else:
#             # Case 1 & 2: Node has 0 or 1 child
#             if root.left is None:
#                 return root.right
#             elif root.right is None:
#                 return root.left

#             # Case 3: Node has 2 children -> replace with inorder successor (min in right subtree)
#             temp = self.find_min(root.right)
#             root.key = temp.key
#             root.right = self.delete(root.right, temp.key)

#         return root


# # --- Execution for the Screen Tasks ---
# tree = BST()
# tokens = [50, 30, 70, 20, 40, 60, 80, 10]

# # Task 1: Insert tokens
# for t in tokens:
#     tree.root = tree.insert(tree.root, t)

# # Task 2: Search for 40
# found = tree.search(tree.root, 40)
# print("Search 40:", "Found" if found else "Not Found")

# # Task 3: Display in sorted order
# print("Sorted Tokens:", end=" ")
# tree.inorder(tree.root)
# print()

# # Task 4: Smallest and Largest
# print("Smallest Token:", tree.find_min(tree.root).key)
# print("Largest Token:", tree.find_max(tree.root).key)

# # Task 5: Delete 70 and display updated BST
# tree.root = tree.delete(tree.root, 70)
# print("After Deleting 70:", end=" ")
# tree.inorder(tree.root)
# print()

class Node:
    def __init__(self,key):
        self.key=key
        self.right=None
        self.left=None
class BST:
    def __init__(self):
        self.root=None

    def insert(self,root,key):
        if root is None:
            return Node(key)
        if key<root.key:
            root.left=self.insert(root.left,key)
        elif key>root.key:
            root.right=self.insert(root.right,key)
        return root
    
    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)
    def search(self,root,key):
        if root is None or root.key==key:
            return root
        if key<root.key:
            return self.search(root.left,key)
        return self.search(root.right,key)
    
    def findMin(self,root):
        while root and root.left:
            root=root.left
        return root.key
    
    def findMax(self,root):
        while root and root.right:
            root=root.right
        return root.key
    
    def delete(self,root,key):
        if root is None:
            return root
        if key<root.key:
            root.left=self.delete(root.left,key)
        elif key>root.key:
            root.right=self.delete(root.right,key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            smallest=self.findMin(root.right)
            root.key=smallest
            root.right=self.delete(root.right,smallest)
        return root
    
    def countNodes(self, root):
      if root is None:
          return 0
      return 1 + self.countNodes(root.left) + self.countNodes(root.right)
    
    def height(self, root):
        if root is None:
           return 0
        return 1 + max(self.height(root.left), self.height(root.right))

b=BST()
for x in [30,50,10,70,40]:
    b.root=b.insert(b.root,x)
b.inorder(b.root)
print("\nSearch 40 :","Found"if b.search(b.root,40) else "Not Found")
print("\nLargest:",b.findMax(b.root))
print("\nSmallest:",b.findMin(b.root))
b.root=b.delete(b.root,70)
print("After Deleting 70:",end=" ")
b.inorder(b.root)
print("\nTotal nodes:",b.countNodes(b.root))
print("\nRoot Height",b.height(b.root))