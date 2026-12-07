"""Simple addition application for the CircleCI laboratory work."""


def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b

def add1(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b

if __name__ == "__main__":
    print(f"2 + 3 = {add(2, 3)}")


