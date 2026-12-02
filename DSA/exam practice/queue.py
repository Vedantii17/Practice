from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        return "Queue Empty"

    def front(self):
        return self.items[0] if not self.is_empty() else "Queue Empty"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print("Queue (Front -> Rear):", list(self.items))

# --- Quick Test ---
q = Queue()
for token in ["P1", "P2", "P3"]:
    q.enqueue(token)
q.display()                          # ['P1', 'P2', 'P3']
print("Serving:", q.dequeue())       # P1
print("Next in line:", q.front())    # P2
q.display()                          # ['P2', 'P3']