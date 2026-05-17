import argparse


def show_time(start_city: int, end_city: int):
    pass


def show_distance(start_city: int, end_city: int):
    pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--start", type=int)
    parser.add_argument("--to", type=int)
    parser.add_argument("--hour", type=str)
    parser.add_argument("--time", action="store_true")
    parser.add_argument("--distance", action="store_true")
    parser.parse_args()

    if parser.time:
        show_time(parser.start, parser.to)
    elif parser.distance:
        show_distance(parser.start, parser.to)
