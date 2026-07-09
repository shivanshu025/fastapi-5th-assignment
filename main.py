from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

events = [
    {
        "id": 1,
        "title": "Python Backend Workshop",
        "category": "Workshop",
        "location": "Hyderabad",
        "date": "2026-07-20",
        "organizer": "Code Club",
        "capacity": 100,
        "is_open": True,
    },
    {
        "id": 2,
        "title": "Tech Career Fair",
        "category": "Career",
        "location": "Bengaluru",
        "date": "2026-07-25",
        "organizer": "Career Connect",
        "capacity": 300,
        "is_open": True,
    },
    {
        "id": 3,
        "title": "Cultural Evening",
        "category": "Cultural",
        "location": "Hyderabad",
        "date": "2026-08-02",
        "organizer": "Arts Forum",
        "capacity": 500,
        "is_open": False,
    },
]


@app.get("/")
def home():
    return {"message": "Event API is running"}


@app.get("/events")
def all_events(
    category: Optional[str] = None,
    location: Optional[str] = None,
    is_open: Optional[bool] = None,
):
    filtered_events = events
    if category:
        filtered_events = [
            event
            for event in filtered_events
            if event["category"].lower() == category.lower()
        ]
    if location:
        filtered_events = [
            event
            for event in filtered_events
            if event["location"].lower() == location.lower()
        ]
    if is_open is not None:
        filtered_events = [
            event for event in filtered_events if event["is_open"] == is_open
        ]
    return filtered_events


@app.get("/events/{event_id}")
def get_event_by_id(event_id: int):
    for event in events:
        if event["id"] == event_id:
            return event
    raise HTTPException(status_code=404, detail="Event not found")


class EventCreate(BaseModel):
    title: str
    category: str
    location: str
    date: str
    organizer: str
    capacity: int
    is_open: bool


class EventUpdate(BaseModel):
    title: str
    category: str
    location: str
    date: str
    organizer: str
    capacity: int
    is_open: bool


class EventPatch(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    location: Optional[str] = None
    date: Optional[str] = None
    organizer: Optional[str] = None
    capacity: Optional[int] = None
    is_open: Optional[bool] = None


@app.post("/events", status_code=201)
def create_event(newEvent: EventCreate):
    new_id = max([event["id"] for event in events], default=0) + 1
    new_event = {"id": new_id, **newEvent.model_dump()}
    events.append(new_event)
    return {"message": "New event added", "event": new_event}


@app.put("/events/{event_id}")
def update_event(event_id: int, updateEvent: EventUpdate):
    for existingEvent in events:
        if existingEvent["id"] == event_id:
            existingEvent.update(updateEvent.model_dump())
            return {
                "message": "Event updated successfully",
                "updated-Event": existingEvent,
            }
    raise HTTPException(status_code=404, detail="Event not found")


@app.patch("/events/{event_id}")
def patch_event(event_id: int, patchEvent: EventPatch):
    for existingEvent in events:
        if existingEvent["id"] == event_id:
            updated_event = patchEvent.model_dump(exclude_unset=True)
            existingEvent.update(updated_event)
            return {
                "message": "Event patched successfully",
                "patched-Event": existingEvent,
            }
    raise HTTPException(status_code=404, detail="Event not found")


@app.delete("/events/{event_id}")
def delete_event(event_id: int):
    for existingEvent in events:
        if existingEvent["id"] == event_id:
            events.remove(existingEvent)
            return {
                "message": "Event deleted successfully",
                "deleted-Event": existingEvent,
            }
    raise HTTPException(status_code=404, detail="Event not found")