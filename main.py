from config import WAYPOINTS
from src.route import RouteEngine


def main():

    print("Downloading route...")

    engine = RouteEngine()

    route = engine.build_route(WAYPOINTS)

    print()
    print(f"Total GPS points : {len(route)}")

    bounds = engine.get_bounds(route)

    print(f"Bounds : {bounds}")


if __name__ == "__main__":
    main()