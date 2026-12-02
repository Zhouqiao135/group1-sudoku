def print_pyramid(height):
    for i in range(height):
        # Calculate leading spaces and stars for row i (0-indexed)
        spaces = " " * i
        stars = " ".join(["*"] * (height - i))
        print(spaces + stars)
print_pyramid(5)