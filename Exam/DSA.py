# Linear Link List

# 1. Define a single Node
class Node:
    def __init__(self, data):
        self.data = data    # The value stored in the node
        self.next = None    # Link to the next node (starts empty)

# 2. Create three separate nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# 3. Link them together in a chain
node1.next = node2
node2.next = node3
# node3.next is already None (end of list)

# 4. Mark the start of the list
head = node1

# 5. Walk through (traverse) and print the list
current = head
while current is not None:
    print(current.data, end=" -> ")
    current = current.next
print("None")