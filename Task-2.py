# Task 2: Demonstrate List Slicing

def list_slicing():
    numbers = list(range(1, 11))
    print("Original list:", numbers)
    extracted = numbers[:5]
    print("Extracted first five elements:", extracted)
    reversed_extracted = extracted[::-1]
    print("Reversed extracted elements:", reversed_extracted)


if __name__ == "__main__":
    list_slicing()
