# class Stack:
#     def __init__(self):
#         self.items = []

#     def push(self, item):
#         self.items.append(item)

#     def pop(self):
#         if not self.is_empty():
#             return self.items.pop()
#         return "Stack Empty"

#     def peek(self):
#         return self.items[-1] if not self.is_empty() else "Stack Empty"

#     def is_empty(self):
#         return len(self.items) == 0

#     def display(self):
#         print("Stack (Top -> Bottom):", self.items[::-1])

# # --- #1 Stack Exam Twist: Balanced Parentheses ---
# def is_balanced(expr):
#     s = Stack()
#     pairs = {')': '(', '}': '{', ']': '['}
#     for ch in expr:
#         if ch in "({[":
#             s.push(ch)
#         elif ch in ")}]":
#             if s.is_empty() or s.pop() != pairs[ch]:
#                 return False
#     return s.is_empty()

# print(is_balanced("{[()]}"))  # True
# print(is_balanced("{[(])}"))  # False/


class Stack:
    def __init__(self):
        self.items = []

    # 1. Push (add to top)
    def push(self, data):
        self.items.append(data)
        print(f"Pushed: {data}")

    # 2. Pop (remove from top)
    def pop(self):
        if self.is_empty():
            print("Stack Underflow! (Empty)")
            return None
        return self.items.pop()

    # 3. Peek (see top element without removing)
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]

    # 4. Check if empty
    def is_empty(self):
        return len(self.items) == 0

    # 5. Display Stack (Top to Bottom)
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        print("Stack (Top -> Bottom):", self.items[::-1])


# --- Main Execution ---
s = Stack()
s.push("Page 1")
s.push("Page 2")
s.push("Page 3")

s.display()
print("Current Page (Peek):", s.peek())
print("Back Button (Pop):", s.pop())
s.display()