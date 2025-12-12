import heapq


def calculate_min_cost(cables: list[int]) -> int:
    """
    Calculate the minimum total cost of merging cables.
    Each merge costs the sum of lengths of the two shortest cables.
    """

    cable_heap = cables[::]
    heapq.heapify(cable_heap)

    total = 0
    while len(cable_heap) > 1:
        shortest_cable_length = heapq.heappop(cable_heap)
        second_shortest_cable_length = heapq.heappop(cable_heap)

        united_cable_length = shortest_cable_length + second_shortest_cable_length
        total += united_cable_length

        heapq.heappush(cable_heap, united_cable_length)

    return total
