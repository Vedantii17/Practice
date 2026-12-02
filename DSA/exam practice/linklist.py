# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None

#     # 1. Insert at End
#     def insert_end(self, data):
#         new_node = Node(data)
#         if self.head is None:
#             self.head = new_node
#             return
#         curr = self.head
#         while curr.next:
#             curr = curr.next
#         curr.next = new_node

#     # 2. Insert at Beginning
#     def insert_begin(self, data):
#         new_node = Node(data)
#         new_node.next = self.head
#         self.head = new_node

#     # 3. Display List
#     def display(self):
#         curr = self.head
#         while curr:
#             print(curr.data, end=" -> ")
#             curr = curr.next
#         print("None")

#     # 4. Search
#     def search(self, key):
#         curr = self.head
#         while curr:
#             if curr.data == key:
#                 return True
#             curr = curr.next
#         return False

#     # 5. Delete by Value
#     def delete(self, key):
#         curr = self.head
#         if curr and curr.data == key:
#             self.head = curr.next
#             return
#         prev = None
#         while curr and curr.data != key:
#             prev = curr
#             curr = curr.next
#         if curr:
#             prev.next = curr.next

# # --- Quick Test ---
# ll = LinkedList()
# for x in [10, 20, 30, 40]:
#     ll.insert_end(x)
# ll.insert_begin(5)
# ll.display()                        # 5 -> 10 -> 20 -> 30 -> 40 -> None
# print("Search 30:", ll.search(30))  # True
# ll.delete(20)
# ll.display()                        # 5 -> 10 -> 30 -> 40 -> None

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Insert at ANY position (Start, Middle, or End)
    def insert(self, new_node, pos):
        if pos == 1:  # Insert node at first position
            new_node.next = self.head
            self.head = new_node
        else:  # Insert node from 2nd to last position
            p = 1
            temp = self.head
            while temp and p != pos - 1:
                temp = temp.next
                p += 1
            if temp is None:
                print("Position out of range!")
                return
            new_node.next = temp.next
            temp.next = new_node

    # 2. Display Linked List
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # 3. Search an Element
    def search(self, key):
        temp = self.head
        pos = 1
        while temp:
            if temp.data == key:
                print(f"Found {key} at position {pos}")
                return
            temp = temp.next
            pos += 1
        print(f"{key} not found")

    # 4. Delete from ANY position (Matching your exact p = 1 logic!)
    def delete(self, pos):
        if self.head is None:
            print("List is empty")
            return
        if pos == 1:  # Delete first node
            self.head = self.head.next
        else:  # Delete from 2nd to last position
            p = 1
            temp = self.head
            while temp and p != pos - 1:
                temp = temp.next
                p += 1
            if temp is None or temp.next is None:
                print("Position out of range!")
                return
            temp.next = temp.next.next

    # 5. Count Total Nodes
    def count(self):
        c = 0
        temp = self.head
        while temp:
            c += 1
            temp = temp.next
        return c


# --- Main Execution ---
ll = LinkedList()

# Insert at start, end, and middle using ONE single method!
ll.insert(Node(10), 1)   # 10 -> None
ll.insert(Node(20), 2)   # 10 -> 20 -> None
ll.insert(Node(40), 3)   # 10 -> 20 -> 40 -> None
ll.insert(Node(30), 3)   # Insert 30 at 3rd position: 10 -> 20 -> 30 -> 40 -> None
ll.insert(Node(5), 1)    # Insert 5 at 1st position:  5 -> 10 -> 20 -> 30 -> 40 -> None

print("Linked List:")
ll.display()

print("Total Nodes:", ll.count())
ll.search(30)

ll.delete(3)             # Delete 3rd node (20)
print("After deleting position 3:")
ll.display()