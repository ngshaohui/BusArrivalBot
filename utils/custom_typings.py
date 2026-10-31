from typing import NamedTuple, TypedDict

type Coordinate = tuple[float, float]
type TimestampISO8601 = str  # "2024-11-26T22:04:48+08:00"


class BusRoute(TypedDict):
    ServiceNo: str
    Operator: str
    Direction: int
    StopSequence: int
    BusStopCode: str
    Distance: float
    WD_FirstBus: str
    WD_LastBus: str
    SAT_FirstBus: str
    SAT_LastBus: str
    SUN_FirstBus: str
    SUN_LastBus: str


class BusStop(TypedDict):
    BusStopCode: str
    RoadName: str
    Description: str
    Latitude: float
    Longitude: float


class NextBusInfo(TypedDict):
    OriginCode: str
    DestinationCode: str
    EstimatedArrival: TimestampISO8601
    Monitored: int
    Latitude: str
    Longitude: str
    VisitNumber: str
    Load: str
    Feature: str
    Type: str


class BusInfo(TypedDict):
    ServiceNo: str
    Operator: str
    NextBus: NextBusInfo
    NextBus2: NextBusInfo
    NextBus3: NextBusInfo


class BusArrivalServiceResponse(TypedDict):
    Services: list[BusInfo]


class UserSettings(NamedTuple):
    show_load: bool
    show_type: bool
    show_sequence: int
