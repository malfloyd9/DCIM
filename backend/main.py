"""
FastAPI app and DB verification. Run from project root:
  uvicorn backend.main:app --reload
  or: python -m backend.main
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from backend.database import engine, get_db
from backend.models import Base, Rack, Device
from backend.schemas import RackCreate, Rack as RackSchema, DeviceCreate, Device as DeviceSchema


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create tables on startup."""
    Base.metadata.create_all(bind=engine)
    yield
    # shutdown: nothing to close for SQLite in-process


app = FastAPI(title="DCIM Build API", lifespan=lifespan)


@app.get("/")
def root():
    return {"status": "ok", "message": "DCIM Build API"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    """Verify DB: create tables, count racks and devices."""
    rack_count = db.query(Rack).count()
    device_count = db.query(Device).count()
    return {
        "database": "ok",
        "racks": rack_count,
        "devices": device_count,
    }


@app.post("/racks", response_model=RackSchema)
def create_rack(payload: RackCreate, db: Session = Depends(get_db)):
    """Create a new rack."""
    rack = Rack(
        name=payload.name,
        location_label=payload.location_label,
        x=payload.x,
        y=payload.y,
        height_u=payload.height_u,
    )
    db.add(rack)
    db.commit()
    db.refresh(rack)
    return rack


@app.post("/devices", response_model=DeviceSchema)
def create_device(payload: DeviceCreate, db: Session = Depends(get_db)):
    """Create a new device in a rack."""
    device = Device(
        hostname=payload.hostname,
        rack_id=payload.rack_id,
        position_u=payload.position_u,
        device_type=payload.device_type,
    )
    db.add(device)
    db.commit()
    db.refresh(device)
    return device


def _run_server():
    """Allow: python -m backend.main"""
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    _run_server()
