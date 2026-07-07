from config import WAYPOINTS
from src.route import RouteEngine
from src.projection import project


def main():

    print("Downloading route...")

    engine = RouteEngine()

    route = engine.build_route(WAYPOINTS)

    print()

    print(f"GPS Points : {len(route)}")

    print()

    print("First projected points:")

    for lon, lat in route[:5]:

        x, y = project(lon, lat)

        print(
            f"{lon:.6f}, {lat:.6f}"
            "  ->  "
            f"{x:.2f}, {y:.2f}"
        )


if __name__ == "__main__":
    main()