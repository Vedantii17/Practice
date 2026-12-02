class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack Empty"

    def peek(self):
        return self.items[-1] if not self.is_empty() else "Stack Empty"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print("Stack (Top -> Bottom):", self.items[::-1])

# --- #1 Stack Exam Twist: Balanced Parentheses ---
def is_balanced(expr):
    s = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    for ch in expr:
        if ch in "({[":
            s.push(ch)
        elif ch in ")}]":
            if s.is_empty() or s.pop() != pairs[ch]:
                return False
    return s.is_empty()

print(is_balanced("{[()]}"))  # True
print(is_balanced("{[(])}"))  # False