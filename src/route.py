import requests

OSRM_URL = "https://router.project-osrm.org"


class RouteEngine:
    def __init__(self):
        self.route = []

    def get_segment(self, start, end):
        url = (
            f"{OSRM_URL}/route/v1/driving/"
            f"{start[1]},{start[0]};"
            f"{end[1]},{end[0]}"
            "?overview=full&geometries=geojson"
        )

        r = requests.get(url, timeout=30)
        r.raise_for_status()

        return r.json()["routes"][0]["geometry"]["coordinates"]

    def build_route(self, waypoints):
        self.route = []

        for i in range(len(waypoints) - 1):

            print(f"Downloading segment {i+1}/{len(waypoints)-1}")

            segment = self.get_segment(
                waypoints[i],
                waypoints[i + 1]
            )

            if self.route:
                segment = segment[1:]

            self.route.extend(segment)

        return self.route

    @staticmethod
    def get_bounds(route):
        lon = [p[0] for p in route]
        lat = [p[1] for p in route]

        return (
            min(lon),
            min(lat),
            max(lon),
            max(lat),
        )