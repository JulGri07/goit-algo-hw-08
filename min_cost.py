import heapq


def min_cost_to_connect_cables(cables):
    """
    Calculates the minimum total cost to connect all cables into one.

    :param cables: List of cable lengths
    :return: Minimum total cost
    """
    if len(cables) <= 1:
        return 0

    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 2, 6]

    result = min_cost_to_connect_cables(cables)
    print("Minimum cost to connect cables:", result)  # Expected output: 29