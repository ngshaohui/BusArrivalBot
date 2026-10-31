import pytest

from utils.custom_typings import BusRoute, BusStop

from .bus_route import BusRouteUtility
from .bus_stops import BusStopUtility

STOPS_DIR_1: list[BusStop] = [
    {
        "BusStopCode": "75009",
        "RoadName": "Tampines Ctrl 1",
        "Description": "Tampines Int",
        "Latitude": 1.35407552367477,
        "Longitude": 103.94339098473914,
    },
    {
        "BusStopCode": "76059",
        "RoadName": "Tampines Ave 5",
        "Description": "Opp Our Tampines Hub",
        "Latitude": 1.35296163572491,
        "Longitude": 103.94165154852797,
    },
    {
        "BusStopCode": "76069",
        "RoadName": "Tampines Ave 5",
        "Description": "Blk 147",
        "Latitude": 1.348675,
        "Longitude": 103.942076,
    },
]

STOPS_DIR_2: list[BusStop] = [
    {
        "BusStopCode": "76061",
        "RoadName": "Tampines Ave 5",
        "Description": "Blk 938",
        "Latitude": 1.3482019444416,
        "Longitude": 103.94189805552267,
    },
    {
        "BusStopCode": "76051",
        "RoadName": "Tampines Ave 5",
        "Description": "Our Tampines Hub",
        "Latitude": 1.35313809279079,
        "Longitude": 103.9412639409046,
    },
    {
        "BusStopCode": "75009",
        "RoadName": "Tampines Ctrl 1",
        "Description": "Tampines Int",
        "Latitude": 1.35407552367477,
        "Longitude": 103.94339098473914,
    },
]

BUS_10_ROUTE: list[BusRoute] = [
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 1,
        "StopSequence": 1,
        "BusStopCode": "75009",
        "Distance": 0,
        "WD_FirstBus": "0500",
        "WD_LastBus": "2300",
        "SAT_FirstBus": "0500",
        "SAT_LastBus": "2300",
        "SUN_FirstBus": "0500",
        "SUN_LastBus": "2300",
    },
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 1,
        "StopSequence": 2,
        "BusStopCode": "76059",
        "Distance": 0.6,
        "WD_FirstBus": "0502",
        "WD_LastBus": "2302",
        "SAT_FirstBus": "0502",
        "SAT_LastBus": "2302",
        "SUN_FirstBus": "0502",
        "SUN_LastBus": "2302",
    },
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 1,
        "StopSequence": 3,
        "BusStopCode": "76069",
        "Distance": 1.1,
        "WD_FirstBus": "0504",
        "WD_LastBus": "2304",
        "SAT_FirstBus": "0504",
        "SAT_LastBus": "2304",
        "SUN_FirstBus": "0503",
        "SUN_LastBus": "2304",
    },
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 2,
        "StopSequence": 72,
        "BusStopCode": "76061",
        "Distance": 30.8,
        "WD_FirstBus": "0705",
        "WD_LastBus": "0117",
        "SAT_FirstBus": "0726",
        "SAT_LastBus": "0117",
        "SUN_FirstBus": "0736",
        "SUN_LastBus": "0113",
    },
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 2,
        "StopSequence": 73,
        "BusStopCode": "76051",
        "Distance": 31.3,
        "WD_FirstBus": "0707",
        "WD_LastBus": "0118",
        "SAT_FirstBus": "0728",
        "SAT_LastBus": "0119",
        "SUN_FirstBus": "0737",
        "SUN_LastBus": "0114",
    },
    {
        "ServiceNo": "10",
        "Operator": "SBST",
        "Direction": 2,
        "StopSequence": 74,
        "BusStopCode": "75009",
        "Distance": 31.9,
        "WD_FirstBus": "0707",
        "WD_LastBus": "0120",
        "SAT_FirstBus": "0730",
        "SAT_LastBus": "0120",
        "SUN_FirstBus": "0739",
        "SUN_LastBus": "0116",
    },
]


@pytest.fixture
def bus_route_utility():
    bus_stop_utility = BusStopUtility(STOPS_DIR_1 + STOPS_DIR_2)
    bus_route_utility = BusRouteUtility(BUS_10_ROUTE, bus_stop_utility)
    return bus_route_utility


def test_route_1(bus_route_utility: BusRouteUtility):
    stops = bus_route_utility.get_route_stops("10", 1)
    assert stops == STOPS_DIR_1


def test_route_2(bus_route_utility: BusRouteUtility):
    stops = bus_route_utility.get_route_stops("10", 2)
    assert stops == STOPS_DIR_2


def test_no_route(bus_route_utility: BusRouteUtility):
    stops = bus_route_utility.get_route_stops("99999", 1)
    assert stops == None
