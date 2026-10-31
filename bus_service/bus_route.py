"""
search for bus stops within a route
"""

from dataclasses import dataclass, field

from bus_service.bus_stops import BusStopUtility
from utils.custom_typings import BusRoute, BusStop


@dataclass(slots=True)
class BusRouteUtility:
    _bus_routes: list[BusRoute]
    _bus_stop_utility: BusStopUtility
    _bus_route_map: dict[tuple[str, int], list[str]] = field(default_factory=dict)

    def __post_init__(self):
        self.create(self._bus_routes)

    def create(self, bus_routes: list[BusRoute]) -> None:
        self._bus_route_map.clear()
        for route in bus_routes:
            service_number = route["ServiceNo"]
            direction = route["Direction"]
            service = (service_number, direction)

            if service not in self._bus_route_map:
                self._bus_route_map[service] = []
            self._bus_route_map[service].append(route["BusStopCode"])

    def get_route_stops(self, bus_number: str, direction: int) -> list[BusStop] | None:
        """
        get list stops along a bus route
        has either 1 or 2 possible directions (loop or bidirectional)
        """
        route = self._bus_route_map.get((bus_number, direction))

        if route is None:
            # possible that route 2 does not exist
            route = self._bus_route_map.get((bus_number, 1))
        if route is None:
            return None

        route_stops = map(self._bus_stop_utility.get_stop_info, route)
        return [route for route in route_stops if route is not None]
