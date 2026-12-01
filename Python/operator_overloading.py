class Box:
    def __init__(self, weight):
        self.weight = weight

    # Overloads the '+' operator
    def __add__(self, other):
        return self.weight + other.weight


b1 = Box(15)
b2 = Box(25)
print(b1 + b2)  # Output: 40