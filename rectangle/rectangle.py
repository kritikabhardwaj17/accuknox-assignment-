"""
Custom Classes in Python — Accuknox Assignment
===============================================

Rectangle class requirements:
1. Requires length: int and width: int to initialize.
2. Must be iterable.
3. When iterated, yields {'length': <value>} first, then {'width': <value>}.
"""


class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        """
        Makes Rectangle iterable.
        First yields the length, then the width — exactly as specified.
        """
        yield {'length': self.length}
        yield {'width': self.width}


# ---------------------------------------------------------------------------
# Quick demo — run: python manage.py shell
#              >>> from rectangle.rectangle import Rectangle, demo
#              >>> demo()
# ---------------------------------------------------------------------------
def demo():
    print("\n" + "=" * 40)
    print("Rectangle Class Demo")
    print("=" * 40)

    rect = Rectangle(10, 5)

    print(f"Created Rectangle(length=10, width=5)\n")
    print("Iterating over rect:")
    for dimension in rect:
        print(f"  {dimension}")

    print("\nUsing list():")
    print(f"  {list(rect)}")
