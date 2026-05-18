import argparse
from graph_logic import (
    import_city,
    calculate_dijkstra_distance,
    calculate_dijkstra_time
)

def show_time(pathways: dict, start_city: str, end_city: str, hour: str):
    if start_city not in pathways:
        print(f"City {start_city} not found")
        return

    if end_city not in pathways:
        print(f"Destination {end_city} not found")
        return
        
    result = calculate_dijkstra_time(pathways, start_city, end_city, hour)
    if result == "inf":
        print(f"Destination {end_city} is unreachable from {start_city}")
    else:
        print(f"Arrival time from {start_city} to {end_city} is {result}")


def show_distance(pathways: dict, start_city: str, end_city: str):
    if start_city not in pathways:
        print(f"City {start_city} not found")
        return

    if end_city not in pathways:
        print(f"Destination {end_city} not found")
        return
        
    result = calculate_dijkstra_distance(pathways, start_city, end_city)
    if result == float('inf'):
        print(f"Destination {end_city} is unreachable from {start_city}")
    else:
        print(f"Distance from {start_city} to {end_city} is {result}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--start", type=str, required=True)
    parser.add_argument("--to", type=str, required=True)
    parser.add_argument("--hour", type=str, default="07:30")
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--time", action="store_true")
    group.add_argument("--distance", action="store_true")
    
    args = parser.parse_args()
    graph = import_city(args.filename)

    if args.time:
        show_time(graph, args.start, args.to, args.hour)
    elif args.distance:
        show_distance(graph, args.start, args.to)