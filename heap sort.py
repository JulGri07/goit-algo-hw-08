import heapq


def heap_sort(numbers):
    """
    Sorts a list of numbers using heap sort (min-heap).

    :param numbers: List of integers
    :return: Sorted list
    """
    heap = []
    
    # Build a min-heap
    for num in numbers:
        heapq.heappush(heap, num)

    # Extract elements in sorted order
    sorted_numbers = []
    while heap:
        sorted_numbers.append(heapq.heappop(heap))

    return sorted_numbers

if __name__ == "__main__":
    numbers = [5, 3, 8, 1, 2, 7]
    sorted_numbers = heap_sort(numbers)
    print("Sorted numbers:", sorted_numbers)  # Expected output: [1, 2, 3, 5, 7, 8]