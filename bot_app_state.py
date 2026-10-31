from dataclasses import dataclass

from telegram.ext import Application

from bus_service.bus_route import BusRouteUtility
from bus_service.bus_stops import BusStopUtility
from storage.adapter import StorageUtility
from user_data.adapter import UserDataAdapter

STATE_KEY = "appstate"


@dataclass(frozen=True, slots=True)
class AppState:
    bus_stop_utility: BusStopUtility
    bus_route_utility: BusRouteUtility
    user_data_adapter: UserDataAdapter
    _storage_utility: StorageUtility


def register_app_state(application: Application, app_state: AppState) -> None:
    application.bot_data[STATE_KEY] = app_state


def get_app_state(application: Application) -> AppState:
    return application.bot_data[STATE_KEY]
