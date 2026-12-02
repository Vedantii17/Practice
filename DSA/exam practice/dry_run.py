# Stack

# stack = []

# # 1. Push (add to top)
# stack.append(10)
# stack.append(20)
# stack.append(30)
# print("After Push:", stack)        # [10, 20, 30]

# # 2. Peek (see top element)
# print("Top element:", stack[-1])   # 30

# # 3. Pop (remove top element)
# removed = stack.pop()
# print("Popped:", removed)          # 30
# print("After Pop:", stack)         # [10, 20]


# Queue

# queue = []

# # 1. Enqueue (add to back)
# queue.append("P1")
# queue.append("P2")
# queue.append("P3")
# print("Queue:", queue)               # ['P1', 'P2', 'P3']

# # 2. Front (who is first)
# print("First in line:", queue[0])    # P1

# # 3. Dequeue (remove from front)
# served = queue.pop(0)
# print("Served:", served)             # P1
# print("After Dequeue:", queue)       # ['P2', 'P3']

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Insert at Start (3 lines)
    def insert_start(self, data):
        n = Node(data)
        n.next = self.head
        self.head = n

    # 2. Insert at End (6 lines)
    def insert_end(self, data):
        n = Node(data)
        if not self.head:
            self.head = n
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = n

    # 3. Delete First Node (2 lines!)
    def delete_start(self):
        if self.head:
            self.head = self.head.next

    # 4. Display (5 lines)
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
