import heapq


def merge_k_lists(lists: list[list[int]]) -> list[int]:
    """
    Merges K sorted list into one list using mean heap.
    """

    heap: list[tuple[int, int, int]] = []
    result: list[int] = []

    for list_index, list_data in enumerate(lists):
        if list_data:
            heapq.heappush(heap, (list_data[0], list_index, 0))

    while heap:
        min_elem, list_index, elem_index = heapq.heappop(heap)
        result.append(min_elem)

        next_elem_index = elem_index + 1
        list_data = lists[list_index]

        if next_elem_index < len(list_data):
            heapq.heappush(
                heap, (list_data[next_elem_index], list_index, next_elem_index)
            )

    return result
