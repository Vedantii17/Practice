class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Insert at End
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # 2. Insert at Beginning
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # 3. Display List
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # 4. Search
    def search(self, key):
        curr = self.head
        while curr:
            if curr.data == key:
                return True
            curr = curr.next
        return False

    # 5. Delete by Value
    def delete(self, key):
        curr = self.head
        if curr and curr.data == key:
            self.head = curr.next
            return
        prev = None
        while curr and curr.data != key:
            prev = curr
            curr = curr.next
        if curr:
            prev.next = curr.next

# --- Quick Test ---
ll = LinkedList()
for x in [10, 20, 30, 40]:
    ll.insert_end(x)
ll.insert_begin(5)
ll.display()                        # 5 -> 10 -> 20 -> 30 -> 40 -> None
print("Search 30:", ll.search(30))  # True
ll.delete(20)
ll.display()                        # 5 -> 10 -> 30 -> 40 -> None