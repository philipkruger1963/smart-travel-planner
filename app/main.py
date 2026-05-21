from datetime import date

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import delete_trip, get_all_trips, init_db, save_trip
from app.models import TripInput
from app.services import build_trip_summary


app = FastAPI(title="Smart Travel Planner")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    trips = get_all_trips()
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "trip": None,
            "trips": trips,
        },
    )


@app.post("/plan", response_class=HTMLResponse)
def plan_trip(
    request: Request,
    start_destination: str = Form(...),
    end_destination: str = Form(...),
    travel_date: date = Form(...),
    distance_km: float = Form(...),
    vehicle_efficiency_l_per_100km: float = Form(...),
    fuel_price_per_litre: float = Form(...),
    stop_preference_type: str = Form(...),
    stop_preference_value: int = Form(...),
):
    trip_input = TripInput(
        start_destination=start_destination,
        end_destination=end_destination,
        travel_date=travel_date,
        distance_km=distance_km,
        vehicle_efficiency_l_per_100km=vehicle_efficiency_l_per_100km,
        fuel_price_per_litre=fuel_price_per_litre,
        stop_preference_type=stop_preference_type,
        stop_preference_value=stop_preference_value,
    )

    trip_summary = build_trip_summary(trip_input)
    trip_summary.id = save_trip(trip_summary)

    trips = get_all_trips()

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "trip": trip_summary,
            "trips": trips,
        },
    )

@app.post("/trips/{trip_id}/delete")
def delete_saved_trip(trip_id: int):
    delete_trip(trip_id)
    return RedirectResponse(url="/", status_code=303)