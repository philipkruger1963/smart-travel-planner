from app.models import TripInput, TripSummary


AVERAGE_SPEED_KMH = 90
STOP_DURATION_HOURS = 0.25


def calculate_fuel_litres(distance_km: float, efficiency_l_per_100km: float) -> float:
    return distance_km * efficiency_l_per_100km / 100


def calculate_fuel_cost(fuel_litres: float, fuel_price_per_litre: float) -> float:
    return fuel_litres * fuel_price_per_litre


def calculate_drive_time_hours(distance_km: float) -> float:
    return distance_km / AVERAGE_SPEED_KMH


def calculate_stop_count(trip: TripInput, drive_time_hours: float) -> int:
    if trip.stop_preference_type == "hours":
        if trip.stop_preference_value <= 0:
            return 0

        return max(0, int(drive_time_hours // trip.stop_preference_value))

    if trip.stop_preference_type == "total":
        return max(0, trip.stop_preference_value)

    return 0


def suggest_stop_locations(
    start_destination: str,
    end_destination: str,
    distance_km: float,
    stop_count: int,
) -> list[str]:
    if stop_count <= 0:
        return []

    interval_km = distance_km / (stop_count + 1)

    stops = []
    for index in range(1, stop_count + 1):
        stop_distance = round(interval_km * index, 1)
        stops.append(
            f"Suggested stop {index}: around {stop_distance} km from "
            f"{start_destination} towards {end_destination}. "
            "Look for nearby fuel stations, rest areas, or restaurants."
        )

    return stops


def build_trip_summary(trip: TripInput) -> TripSummary:
    estimated_fuel_litres = calculate_fuel_litres(
        trip.distance_km,
        trip.vehicle_efficiency_l_per_100km,
    )
    estimated_fuel_cost = calculate_fuel_cost(
        estimated_fuel_litres,
        trip.fuel_price_per_litre,
    )
    estimated_drive_time_hours = calculate_drive_time_hours(trip.distance_km)
    stop_count = calculate_stop_count(trip, estimated_drive_time_hours)

    stop_locations = suggest_stop_locations(
        trip.start_destination,
        trip.end_destination,
        trip.distance_km,
        stop_count,
    )

    estimated_total_time_hours = estimated_drive_time_hours + (
        len(stop_locations) * STOP_DURATION_HOURS
    )

    return TripSummary(
        id=None,
        start_destination=trip.start_destination,
        end_destination=trip.end_destination,
        travel_date=str(trip.travel_date),
        distance_km=round(trip.distance_km, 2),
        vehicle_efficiency_l_per_100km=round(trip.vehicle_efficiency_l_per_100km, 2),
        fuel_price_per_litre=round(trip.fuel_price_per_litre, 2),
        estimated_fuel_litres=round(estimated_fuel_litres, 2),
        estimated_fuel_cost=round(estimated_fuel_cost, 2),
        estimated_drive_time_hours=round(estimated_drive_time_hours, 2),
        estimated_total_time_hours=round(estimated_total_time_hours, 2),
        stop_locations=stop_locations,
    )