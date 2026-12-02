# from collections import deque

# class Queue:
#     def __init__(self):
#         self.items = deque()

#     def enqueue(self, item):
#         self.items.append(item)

#     def dequeue(self):
#         if not self.is_empty():
#             return self.items.popleft()
#         return "Queue Empty"

#     def front(self):
#         return self.items[0] if not self.is_empty() else "Queue Empty"

#     def is_empty(self):
#         return len(self.items) == 0

#     def display(self):
#         print("Queue (Front -> Rear):", list(self.items))

# # --- Quick Test ---
# q = Queue()
# for token in ["P1", "P2", "P3"]:
#     q.enqueue(token)
# q.display()                          # ['P1', 'P2', 'P3']
# print("Serving:", q.dequeue())       # P1
# print("Next in line:", q.front())    # P2
# q.display()                          # ['P2', 'P3']

class Queue:
    def __init__(self):
        self.items = []

    # 1. Enqueue (add to rear/end)
    def enqueue(self, data):
        self.items.append(data)
        print(f"Added to queue: {data}")

    # 2. Dequeue (remove from front/start)
    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow! (Empty)")
            return None
        return self.items.pop(0)

    # 3. Front (see first person without removing)
    def front(self):
        if self.is_empty():
            return "Queue is empty"
        return self.items[0]

    # 4. Check if empty
    def is_empty(self):
        return len(self.items) == 0

    # 5. Display Queue (Front to Rear)
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        print("Queue (Front -> Rear):", self.items)


# --- Main Execution ---
q = Queue()
q.enqueue("Patient 101")
q.enqueue("Patient 102")
q.enqueue("Patient 103")

q.display()
print("Next to see doctor (Front):", q.front())
print("Serving:", q.dequeue())
q.display()