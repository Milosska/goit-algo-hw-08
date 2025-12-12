from src.decorators import handle_errors
from src.constants import cables
from src.handlers import calculate_min_cost


@handle_errors
def main():
    cable_lengths = [cable["length"] for cable in cables]

    total = calculate_min_cost(cable_lengths)

    print(f"Total cost: {total}")


if __name__ == "__main__":
    main()
