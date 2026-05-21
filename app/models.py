from dataclasses import dataclass
from datetime import date


@dataclass
class TripInput:
    start_destination: str
    end_destination: str
    travel_date: date
    distance_km: float
    vehicle_efficiency_l_per_100km: float
    fuel_price_per_litre: float
    stop_preference_type: str
    stop_preference_value: int


@dataclass
class TripSummary:
    id: int | None
    start_destination: str
    end_destination: str
    travel_date: str
    distance_km: float
    vehicle_efficiency_l_per_100km: float
    fuel_price_per_litre: float
    estimated_fuel_litres: float
    estimated_fuel_cost: float
    estimated_drive_time_hours: float
    estimated_total_time_hours: float
    stop_locations: list[str]