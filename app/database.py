import json
import sqlite3
from pathlib import Path

from app.models import TripSummary


DATABASE_PATH = Path("trips.db")


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def init_db():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS trips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                start_destination TEXT NOT NULL,
                end_destination TEXT NOT NULL,
                travel_date TEXT NOT NULL,
                distance_km REAL NOT NULL,
                vehicle_efficiency_l_per_100km REAL NOT NULL,
                fuel_price_per_litre REAL NOT NULL,
                estimated_fuel_litres REAL NOT NULL,
                estimated_fuel_cost REAL NOT NULL,
                estimated_drive_time_hours REAL NOT NULL,
                estimated_total_time_hours REAL NOT NULL,
                stop_locations TEXT NOT NULL
            )
            """
        )
        connection.commit()


def save_trip(trip: TripSummary) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO trips (
                start_destination,
                end_destination,
                travel_date,
                distance_km,
                vehicle_efficiency_l_per_100km,
                fuel_price_per_litre,
                estimated_fuel_litres,
                estimated_fuel_cost,
                estimated_drive_time_hours,
                estimated_total_time_hours,
                stop_locations
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                trip.start_destination,
                trip.end_destination,
                trip.travel_date,
                trip.distance_km,
                trip.vehicle_efficiency_l_per_100km,
                trip.fuel_price_per_litre,
                trip.estimated_fuel_litres,
                trip.estimated_fuel_cost,
                trip.estimated_drive_time_hours,
                trip.estimated_total_time_hours,
                json.dumps(trip.stop_locations),
            ),
        )
        connection.commit()
        return int(cursor.lastrowid)

def delete_trip(trip_id: int) -> None:
    with get_connection() as connection:
        connection.execute(
            """
            DELETE FROM trips
            WHERE id = ?
            """,
            (trip_id,),
        )
        connection.commit()


def get_all_trips() -> list[TripSummary]:
    with get_connection() as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT *
            FROM trips
            ORDER BY id DESC
            """
        ).fetchall()

    trips = []
    for row in rows:
        trips.append(
            TripSummary(
                id=row["id"],
                start_destination=row["start_destination"],
                end_destination=row["end_destination"],
                travel_date=row["travel_date"],
                distance_km=row["distance_km"],
                vehicle_efficiency_l_per_100km=row["vehicle_efficiency_l_per_100km"],
                fuel_price_per_litre=row["fuel_price_per_litre"],
                estimated_fuel_litres=row["estimated_fuel_litres"],
                estimated_fuel_cost=row["estimated_fuel_cost"],
                estimated_drive_time_hours=row["estimated_drive_time_hours"],
                estimated_total_time_hours=row["estimated_total_time_hours"],
                stop_locations=json.loads(row["stop_locations"]),
            )
        )

    return trips