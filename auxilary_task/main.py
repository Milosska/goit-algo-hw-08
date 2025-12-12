from src.decorators import handle_errors
from src.helpers import merge_k_lists


@handle_errors
def main():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]

    merged_list = merge_k_lists(lists)

    print("Відсортований список:", merged_list)


if __name__ == "__main__":
    main()
